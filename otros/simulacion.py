# =============================================================================
#  SCRIPT DE ANIMACION - TARRO INDUSTRIAL METALICO
#  Autodesk Fusion 360 API (Python)
#  
#  Descripcion:
#    Configura la animacion de exhibicion del ensamblaje de dos tarros
#    industriales (botes de pintura/tinta). El Tarro_Superior desciende
#    desde Z=+150mm hasta encajar 30mm dentro del Tarro_Base, seguido
#    de una rotacion Turntable de 360° del conjunto completo.
#
#  Dimensiones del tarro:
#    - Diametro boca (Ø Mayor): 192 mm
#    - Diametro base (Ø Menor): 175 mm
#    - Altura total:             130 mm
#    - Espesor lamina:           1.5 mm
#    - Profundidad de acople:    30 mm
#
#  Uso:
#    1. Abrir el ensamblaje "Tarro_Industrial_Ensamblaje" en Fusion 360
#    2. Ir a Tools > Scripts and Add-Ins > Run Script
#    3. Seleccionar este archivo
#
#  ALTERNATIVA MANUAL (Motion Study via UI):
#    Ver instrucciones al final de este archivo.
# =============================================================================

import adsk.core
import adsk.fusion
import math
import traceback


# ─── CONFIGURACION DE LA ANIMACION ────────────────────────────────────────────
FPS             = 30          # fotogramas por segundo
DURACION_S      = 10          # duracion total en segundos
Z_INICIO_MM     = 150.0       # altura inicial del Tarro_Superior sobre la boca del base
Z_ACOPLE_MM     = -30.0       # profundidad de insercion (negativo = dentro del base)
T_DESCENSO_S    = 4.0         # segundos que dura el descenso
T_ESPERA_S      = 1.0         # pausa antes de iniciar la rotacion
T_ROTACION_S    = 5.0         # segundos para completar 360° (turntable)
# ──────────────────────────────────────────────────────────────────────────────


def ease_in_out(t: float) -> float:
    """Funcion de suavizado cosenoidal para movimiento natural (ease-in/ease-out)."""
    return 0.5 * (1 - math.cos(math.pi * t))


def interpolate(v_start: float, v_end: float, t_norm: float) -> float:
    """Interpolacion lineal con suavizado."""
    return v_start + (v_end - v_start) * ease_in_out(t_norm)


def run(_context: str):
    app = adsk.core.Application.get()
    ui  = app.userInterface

    try:
        des  = adsk.fusion.Design.cast(app.activeProduct)
        root = des.rootComponent

        # ── Verificar que el ensamblaje esta cargado ──────────────────────────
        if root.occurrences.count < 2:
            ui.messageBox(
                'ERROR: Se requieren al menos 2 ocurrencias en el ensamblaje.\n'
                'Abrir el archivo "Tarro_Industrial_Ensamblaje".',
                'Tarro Industrial - Animacion'
            )
            return

        occ_base = root.occurrences.item(0)   # Tarro_Base:1   en Y=0
        occ_sup  = root.occurrences.item(1)   # Tarro_Base:2   posicion inicial

        # Posicion de la boca del Tarro_Base en coordenadas mundo
        # (el tarro tiene altura 130mm = 13cm, eje en Y)
        H_TARRO_CM = 13.0    # 130mm en cm (unidad interna Fusion)

        # Posicion Y de acople (base del Tarro_Superior cuando encaja 30mm)
        # Tarro_Superior.base_Y = Tarro_Base.tope_Y - Stack_Z
        # = 13.0cm - 3.0cm = 10.0cm
        Y_acople_cm = H_TARRO_CM - (abs(Z_ACOPLE_MM) / 10.0)   # = 10.0 cm

        # Posicion Y inicial (Tarro_Superior flota 150mm sobre la boca del base)
        # = 13.0cm + 15.0cm = 28.0cm
        Y_inicio_cm = H_TARRO_CM + (Z_INICIO_MM / 10.0)         # = 28.0 cm

        print(f'Y inicial  del Tarro_Superior: {Y_inicio_cm*10:.1f} mm')
        print(f'Y de acople del Tarro_Superior: {Y_acople_cm*10:.1f} mm')
        print(f'Profundidad de insercion: {(H_TARRO_CM - Y_acople_cm)*10:.1f} mm')

        # ── Animacion: DESCENSO del Tarro_Superior ────────────────────────────
        # Iteramos frame a frame moviendo la transformacion de la ocurrencia
        # NOTA: Fusion Motion Study API no esta completamente expuesta.
        # Este script realiza la animacion mediante un bucle de transformaciones
        # que puede grabarse con la funcion de grabacion de pantalla de Fusion.

        total_frames = int(DURACION_S * FPS)
        frames_descenso = int(T_DESCENSO_S * FPS)
        frames_espera   = int(T_ESPERA_S * FPS)
        frames_rotacion = int(T_ROTACION_S * FPS)

        print(f'\nIniciando animacion: {total_frames} frames @ {FPS}fps = {DURACION_S}s')
        print('Presionar ESC en Fusion para cancelar si es necesario...')

        import time

        for frame in range(total_frames + 1):
            t_abs = frame / FPS   # tiempo absoluto en segundos

            # ── FASE 1: DESCENSO (0 a T_DESCENSO_S) ──────────────────────────
            if t_abs <= T_DESCENSO_S:
                t_norm = t_abs / T_DESCENSO_S
                y_cm   = interpolate(Y_inicio_cm, Y_acople_cm, t_norm)
                rot_y  = 0.0

            # ── FASE 2: ESPERA (T_DESCENSO_S a T_DESCENSO_S + T_ESPERA_S) ───
            elif t_abs <= (T_DESCENSO_S + T_ESPERA_S):
                y_cm  = Y_acople_cm
                rot_y = 0.0

            # ── FASE 3: ROTACION TURNTABLE (resto del tiempo) ─────────────────
            else:
                t_rot  = t_abs - T_DESCENSO_S - T_ESPERA_S
                t_norm = min(t_rot / T_ROTACION_S, 1.0)
                y_cm   = Y_acople_cm
                rot_y  = t_norm * 2 * math.pi   # 0 a 360 grados

            # ── Aplicar transformacion al Tarro_Superior ──────────────────────
            mat = adsk.core.Matrix3D.create()

            if rot_y != 0.0:
                # Rotacion del CONJUNTO sobre el eje Y global (turntable)
                # Rotamos occ_base y occ_sup juntos
                rot_mat = adsk.core.Matrix3D.create()
                rot_mat.setToRotation(
                    rot_y,
                    adsk.core.Vector3D.create(0, 1, 0),
                    adsk.core.Point3D.create(0, 0, 0)
                )
                # Posicion del Tarro_Base con rotacion
                mat0 = adsk.core.Matrix3D.create()
                mat0.setToRotation(
                    rot_y,
                    adsk.core.Vector3D.create(0, 1, 0),
                    adsk.core.Point3D.create(0, 0, 0)
                )
                occ_base.transform = mat0

                # Posicion del Tarro_Superior con rotacion + traslacion Y
                mat1 = adsk.core.Matrix3D.create()
                mat1.setToRotation(
                    rot_y,
                    adsk.core.Vector3D.create(0, 1, 0),
                    adsk.core.Point3D.create(0, 0, 0)
                )
                mat1.translation = adsk.core.Vector3D.create(0, y_cm, 0)
                occ_sup.transform = mat1
            else:
                # Solo traslacion vertical
                mat_base = adsk.core.Matrix3D.create()
                occ_base.transform = mat_base

                mat_sup = adsk.core.Matrix3D.create()
                mat_sup.translation = adsk.core.Vector3D.create(0.0, y_cm, 0.0)
                occ_sup.transform = mat_sup

            # Forzar refresco de la vista
            adsk.doEvents()

            # Pequena pausa para visualizacion (ajustar segun velocidad del PC)
            # time.sleep(1.0 / FPS)  # Descomentar para velocidad real

            if frame % FPS == 0:
                print(f'  t={t_abs:.1f}s | Y_sup={y_cm*10:.1f}mm | rot={math.degrees(rot_y):.0f}°')

        print()
        print('Animacion completada.')
        print(f'Posicion final del Tarro_Superior: Y={Y_acople_cm*10:.1f}mm (acoplado)')

        # ── Dejar el modelo en posicion de acople final ───────────────────────
        mat_final = adsk.core.Matrix3D.create()
        mat_final.translation = adsk.core.Vector3D.create(0.0, Y_acople_cm, 0.0)
        occ_sup.transform = mat_final

        ui.messageBox(
            'Animacion completada exitosamente.\n\n'
            f'Duracion: {DURACION_S} segundos\n'
            f'Frames:   {total_frames} @ {FPS}fps\n\n'
            'El Tarro_Superior quedo en posicion de acople:\n'
            f'  Insercion: {abs(Z_ACOPLE_MM):.0f}mm dentro del Tarro_Base\n\n'
            'Para grabar el video de exhibicion:\n'
            '  1. Usar OBS Studio o la grabacion integrada de Windows (Win+G)\n'
            '  2. Ejecutar este script nuevamente\n'
            '  3. Escala 1:1 real (192mm diametro)',
            'Tarro Industrial - Animacion Completada'
        )

    except Exception:
        print(traceback.format_exc())
        if ui:
            ui.messageBox(f'Error:\n{traceback.format_exc()}')


# =============================================================================
#  INSTRUCCIONES PARA MOTION STUDY MANUAL EN FUSION 360
# =============================================================================
#
#  Si prefieres usar la interfaz de Motion Study de Fusion:
#
#  1. Con el ensamblaje abierto, ir a la pestana "Animation" (barra inferior)
#
#  2. En la Timeline de Animacion:
#     Keyframe 1 (t=0s):
#       - Tarro_Superior posicion Y = +280mm (sobre el base)
#       - Usar "Set Key" para ambas ocurrencias
#
#     Keyframe 2 (t=4s):
#       - Mover Tarro_Superior a Y = +100mm (acoplado 30mm)
#       - El Slider Joint lo guia automaticamente en el eje Y
#
#     Keyframe 3 (t=5s):
#       - Pausa (sin cambios)
#
#     Keyframe 4 (t=10s):
#       - Seleccionar el ROOT del ensamblaje
#       - Rotar 360° sobre eje Y (turntable)
#       - Usar "Rotate" con 360° en el campo de rotacion
#
#  3. Configurar:
#     - FPS: 30
#     - Resolucion: 1920x1080 (Full HD) o 3840x2160 (4K)
#     - Fondo: blanco o gris neutro
#     - Render: "Realistic" para efecto metalico
#
#  4. Exportar: Animation > Publish > MP4 / AVI
#
# =============================================================================
#
#  VALORES CLAVE DEL MODELO:
#    Tarro_Base:1    en Y = 0 mm    (piso, fijo)
#    Tarro_Superior  en Y = +280mm  (inicio: 150mm sobre la boca del base)
#    Tarro_Superior  en Y = +100mm  (acoplado: 30mm dentro del base)
#    Joint:          Slider en eje Y (axial del tarro)
#
# =============================================================================