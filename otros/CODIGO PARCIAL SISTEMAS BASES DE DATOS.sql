-- ============================================================
--  SISTEMA DE ESCRUTINIO "COLOMBIA 2026"
--  Oracle Autonomous Database - PL/SQL
--  Fecha: 10 de marzo de 2026
-- ============================================================
-- INSTRUCCIONES:
--   Ejecutar en Oracle SQL Developer o SQL*Plus.
--   Se recomienda ejecutar sección por sección.
--   El usuario de conexión debe tener permisos:
--   CREATE TABLE, CREATE SEQUENCE, CREATE PROCEDURE,
--   CREATE FUNCTION, CREATE TRIGGER.
-- ============================================================


-- ============================================================
-- LIMPIEZA PREVIA (si se re-ejecuta el script)
-- Se usa BEGIN/EXCEPTION para ignorar el error si no existen
-- ============================================================

BEGIN
    -- Triggers
    EXECUTE IMMEDIATE 'DROP TRIGGER TRG_AUDITA_VOTOS';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    -- Procedimientos
    EXECUTE IMMEDIATE 'DROP PROCEDURE PRC_REGISTRAR_ESCRUTINIO';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    -- Funciones
    EXECUTE IMMEDIATE 'DROP FUNCTION FN_TOTAL_VALIDOS_PARTIDO';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

BEGIN
    -- Tablas (en orden inverso por FK)
    EXECUTE IMMEDIATE 'DROP TABLE AUDITORIA_VOTOS   CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE VOTOS_TECNICOS    CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE RESULTADO_MESA    CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE CANDIDATO         CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE PARTIDO           CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE CORPORACION       CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE MESA              CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE PUESTO            CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE MUNICIPIO         CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/
BEGIN
    EXECUTE IMMEDIATE 'DROP TABLE DEPARTAMENTO      CASCADE CONSTRAINTS PURGE';
EXCEPTION WHEN OTHERS THEN NULL;
END;
/

-- Sequences
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_DEPARTAMENTO'; EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_MUNICIPIO';    EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_PUESTO';       EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_MESA';         EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_CORPORACION';  EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_PARTIDO';      EXCEPTION WHEN OTHERS THEN NULL; END;
/
BEGIN EXECUTE IMMEDIATE 'DROP SEQUENCE SEQ_AUDITORIA';    EXCEPTION WHEN OTHERS THEN NULL; END;
/


-- ============================================================
-- FASE 1: MODELADO — DDL
-- ============================================================

-- ------------------------------------------------------------
-- SEQUENCES (reemplazan el AUTO_INCREMENT de MySQL en Oracle)
-- ------------------------------------------------------------
CREATE SEQUENCE SEQ_DEPARTAMENTO START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_MUNICIPIO    START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_PUESTO       START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_MESA         START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_CORPORACION  START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_PARTIDO      START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;
CREATE SEQUENCE SEQ_AUDITORIA    START WITH 1 INCREMENT BY 1 NOCACHE NOCYCLE;

-- ------------------------------------------------------------
-- 1. DEPARTAMENTO
-- ------------------------------------------------------------
CREATE TABLE DEPARTAMENTO (
    ID_DEPARTAMENTO   NUMBER(10)    NOT NULL,
    NOMBRE            VARCHAR2(100) NOT NULL,
    CONSTRAINT PK_DEPARTAMENTO PRIMARY KEY (ID_DEPARTAMENTO)
);

-- ------------------------------------------------------------
-- 2. MUNICIPIO
-- ------------------------------------------------------------
CREATE TABLE MUNICIPIO (
    ID_MUNICIPIO      NUMBER(10)    NOT NULL,
    NOMBRE            VARCHAR2(100) NOT NULL,
    ID_DEPARTAMENTO   NUMBER(10)    NOT NULL,
    CONSTRAINT PK_MUNICIPIO  PRIMARY KEY (ID_MUNICIPIO),
    CONSTRAINT FK_MUN_DEP    FOREIGN KEY (ID_DEPARTAMENTO)
        REFERENCES DEPARTAMENTO(ID_DEPARTAMENTO)
);

-- ------------------------------------------------------------
-- 3. PUESTO  (sede de votación)
-- ------------------------------------------------------------
CREATE TABLE PUESTO (
    ID_PUESTO         NUMBER(10)    NOT NULL,
    NOMBRE            VARCHAR2(150) NOT NULL,
    DIRECCION         VARCHAR2(200),
    ID_MUNICIPIO      NUMBER(10)    NOT NULL,
    CONSTRAINT PK_PUESTO  PRIMARY KEY (ID_PUESTO),
    CONSTRAINT FK_PUE_MUN FOREIGN KEY (ID_MUNICIPIO)
        REFERENCES MUNICIPIO(ID_MUNICIPIO)
);

-- ------------------------------------------------------------
-- 4. MESA
-- ------------------------------------------------------------
CREATE TABLE MESA (
    ID_MESA           NUMBER(10)    NOT NULL,
    NUMERO_MESA       NUMBER(5)     NOT NULL,
    ID_PUESTO         NUMBER(10)    NOT NULL,
    CONSTRAINT PK_MESA        PRIMARY KEY (ID_MESA),
    CONSTRAINT FK_MES_PUE     FOREIGN KEY (ID_PUESTO)
        REFERENCES PUESTO(ID_PUESTO),
    CONSTRAINT UQ_MESA_PUESTO UNIQUE (NUMERO_MESA, ID_PUESTO)
);

-- ------------------------------------------------------------
-- 5. CORPORACION
--    CHECK CONSTRAINT: solo admite 'SENADO', 'CAMARA', 'CONSULTA'
-- ------------------------------------------------------------
CREATE TABLE CORPORACION (
    ID_CORPORACION    NUMBER(10)    NOT NULL,
    NOMBRE            VARCHAR2(100) NOT NULL,
    TIPO_CORPORACION  VARCHAR2(20)  NOT NULL,
    CONSTRAINT PK_CORPORACION PRIMARY KEY (ID_CORPORACION),
    CONSTRAINT CHK_TIPO_CORP  CHECK (
        TIPO_CORPORACION IN ('SENADO', 'CAMARA', 'CONSULTA')
    )
);

-- ------------------------------------------------------------
-- 6. PARTIDO
-- ------------------------------------------------------------
CREATE TABLE PARTIDO (
    ID_PARTIDO        NUMBER(10)    NOT NULL,
    NOMBRE            VARCHAR2(150) NOT NULL,
    SIGLA             VARCHAR2(20),
    CONSTRAINT PK_PARTIDO PRIMARY KEY (ID_PARTIDO)
);

-- ------------------------------------------------------------
-- 7. CANDIDATO
--    LLAVE COMPUESTA: partido + numero + corporacion + departamento
--
--    JUSTIFICACION DE LLAVE COMPUESTA:
--    La Camara de Representantes es de circunscripcion departamental,
--    por lo tanto el candidato #5 del Partido Liberal en Antioquia
--    es una persona DISTINTA al candidato #5 del mismo partido en
--    Cundinamarca. Sin incluir ID_DEPARTAMENTO en la PK, el sistema
--    no podria diferenciarlos y se generaria ambiguedad en el
--    escrutinio. Para el Senado (circunscripcion nacional) se usa
--    ID_DEPARTAMENTO = 0 como valor comodin unico.
--    El NUMERO_CANDIDATO = 0 representa el voto al logo del partido
--    (listas cerradas o preferentes sin marca de candidato).
-- ------------------------------------------------------------
CREATE TABLE CANDIDATO (
    ID_PARTIDO        NUMBER(10)    NOT NULL,
    NUMERO_CANDIDATO  NUMBER(3)     NOT NULL,  -- 0 = voto al logo/partido
    ID_CORPORACION    NUMBER(10)    NOT NULL,
    ID_DEPARTAMENTO   NUMBER(10)    NOT NULL,  -- 0 = nacional (Senado)
    NOMBRE_CANDIDATO  VARCHAR2(200),
    CONSTRAINT PK_CANDIDATO   PRIMARY KEY (
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO
    ),
    CONSTRAINT FK_CAN_PARTIDO FOREIGN KEY (ID_PARTIDO)
        REFERENCES PARTIDO(ID_PARTIDO),
    CONSTRAINT FK_CAN_CORP    FOREIGN KEY (ID_CORPORACION)
        REFERENCES CORPORACION(ID_CORPORACION),
    CONSTRAINT CHK_NUM_CAND   CHECK (NUMERO_CANDIDATO BETWEEN 0 AND 100)
);

-- ------------------------------------------------------------
-- 8. RESULTADO_MESA
--    PK compuesta garantiza unicidad por mesa + candidato completo
-- ------------------------------------------------------------
CREATE TABLE RESULTADO_MESA (
    ID_MESA           NUMBER(10)    NOT NULL,
    ID_PARTIDO        NUMBER(10)    NOT NULL,
    NUMERO_CANDIDATO  NUMBER(3)     NOT NULL,
    ID_CORPORACION    NUMBER(10)    NOT NULL,
    ID_DEPARTAMENTO   NUMBER(10)    NOT NULL,
    VOTOS             NUMBER(10)    DEFAULT 0 NOT NULL,
    CONSTRAINT PK_RESULTADO PRIMARY KEY (
        ID_MESA,
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO
    ),
    CONSTRAINT FK_RES_MESA  FOREIGN KEY (ID_MESA)
        REFERENCES MESA(ID_MESA),
    CONSTRAINT FK_RES_CAND  FOREIGN KEY (
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO
    ) REFERENCES CANDIDATO (
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO
    ),
    CONSTRAINT CHK_VOTOS_POS CHECK (VOTOS >= 0)
);

-- ------------------------------------------------------------
-- 9. VOTOS_TECNICOS
--    Un registro por mesa/corporacion con los tres tipos
-- ------------------------------------------------------------
CREATE TABLE VOTOS_TECNICOS (
    ID_MESA             NUMBER(10)  NOT NULL,
    ID_CORPORACION      NUMBER(10)  NOT NULL,
    VOTOS_BLANCO        NUMBER(10)  DEFAULT 0 NOT NULL,
    VOTOS_NULOS         NUMBER(10)  DEFAULT 0 NOT NULL,
    VOTOS_NO_MARCADOS   NUMBER(10)  DEFAULT 0 NOT NULL,
    CONSTRAINT PK_VOT_TEC  PRIMARY KEY (ID_MESA, ID_CORPORACION),
    CONSTRAINT FK_VT_MESA  FOREIGN KEY (ID_MESA)
        REFERENCES MESA(ID_MESA),
    CONSTRAINT FK_VT_CORP  FOREIGN KEY (ID_CORPORACION)
        REFERENCES CORPORACION(ID_CORPORACION),
    CONSTRAINT CHK_VB  CHECK (VOTOS_BLANCO      >= 0),
    CONSTRAINT CHK_VN  CHECK (VOTOS_NULOS        >= 0),
    CONSTRAINT CHK_VM  CHECK (VOTOS_NO_MARCADOS  >= 0)
);

-- ------------------------------------------------------------
-- 10. AUDITORIA_VOTOS  (usada por el trigger)
-- ------------------------------------------------------------
CREATE TABLE AUDITORIA_VOTOS (
    ID_AUDITORIA      NUMBER(10)    NOT NULL,
    USUARIO           VARCHAR2(100) NOT NULL,
    FECHA_HORA        DATE          NOT NULL,
    ID_MESA           NUMBER(10),
    ID_PARTIDO        NUMBER(10),
    NUMERO_CANDIDATO  NUMBER(3),
    ID_CORPORACION    NUMBER(10),
    ID_DEPARTAMENTO   NUMBER(10),
    VOTOS_ANTERIOR    NUMBER(10),
    VOTOS_NUEVO       NUMBER(10),
    CONSTRAINT PK_AUDITORIA PRIMARY KEY (ID_AUDITORIA)
);


-- ============================================================
-- DATOS DE PRUEBA
-- ============================================================

-- DEPARTAMENTOS
INSERT INTO DEPARTAMENTO VALUES (SEQ_DEPARTAMENTO.NEXTVAL, 'ANTIOQUIA');
INSERT INTO DEPARTAMENTO VALUES (SEQ_DEPARTAMENTO.NEXTVAL, 'CUNDINAMARCA');
INSERT INTO DEPARTAMENTO VALUES (SEQ_DEPARTAMENTO.NEXTVAL, 'VALLE DEL CAUCA');

-- MUNICIPIOS
INSERT INTO MUNICIPIO VALUES (SEQ_MUNICIPIO.NEXTVAL, 'MEDELLÍN', 1);
INSERT INTO MUNICIPIO VALUES (SEQ_MUNICIPIO.NEXTVAL, 'BOGOTÁ',   2);
INSERT INTO MUNICIPIO VALUES (SEQ_MUNICIPIO.NEXTVAL, 'CALI',     3);

-- PUESTOS
INSERT INTO PUESTO VALUES (SEQ_PUESTO.NEXTVAL, 'IE SAN JOSÉ',  'CLL 10 # 20-30', 1);
INSERT INTO PUESTO VALUES (SEQ_PUESTO.NEXTVAL, 'IE NACIONAL',  'KR  7 # 11-00',  2);
INSERT INTO PUESTO VALUES (SEQ_PUESTO.NEXTVAL, 'IE DEL VALLE', 'AV 2N # 25-10',  3);

-- MESAS
INSERT INTO MESA VALUES (SEQ_MESA.NEXTVAL, 1, 1);
INSERT INTO MESA VALUES (SEQ_MESA.NEXTVAL, 2, 1);
INSERT INTO MESA VALUES (SEQ_MESA.NEXTVAL, 1, 2);
INSERT INTO MESA VALUES (SEQ_MESA.NEXTVAL, 1, 3);

-- CORPORACIONES
INSERT INTO CORPORACION VALUES (SEQ_CORPORACION.NEXTVAL, 'SENADO DE LA REPÚBLICA',       'SENADO');
INSERT INTO CORPORACION VALUES (SEQ_CORPORACION.NEXTVAL, 'CÁMARA DE REPRESENTANTES',     'CAMARA');
INSERT INTO CORPORACION VALUES (SEQ_CORPORACION.NEXTVAL, 'CONSULTA INTERPARTIDISTA 2026','CONSULTA');

-- PARTIDOS
INSERT INTO PARTIDO VALUES (SEQ_PARTIDO.NEXTVAL, 'PARTIDO LIBERAL COLOMBIANO', 'PL');
INSERT INTO PARTIDO VALUES (SEQ_PARTIDO.NEXTVAL, 'PARTIDO CONSERVADOR',        'PC');
INSERT INTO PARTIDO VALUES (SEQ_PARTIDO.NEXTVAL, 'CAMBIO RADICAL',             'CR');

-- CANDIDATOS SENADO (ID_DEPARTAMENTO = 0 → circunscripcion nacional)
INSERT INTO CANDIDATO VALUES (1, 0, 1, 0, 'VOTO AL LOGO - PL SENADO');
INSERT INTO CANDIDATO VALUES (1, 1, 1, 0, 'CANDIDATO 1 PL SENADO');
INSERT INTO CANDIDATO VALUES (1, 2, 1, 0, 'CANDIDATO 2 PL SENADO');
INSERT INTO CANDIDATO VALUES (2, 0, 1, 0, 'VOTO AL LOGO - PC SENADO');
INSERT INTO CANDIDATO VALUES (2, 1, 1, 0, 'CANDIDATO 1 PC SENADO');

-- CANDIDATOS CAMARA ANTIOQUIA (ID_DEPARTAMENTO = 1)
INSERT INTO CANDIDATO VALUES (1, 0, 2, 1, 'VOTO AL LOGO - PL CAMARA ANTIOQUIA');
INSERT INTO CANDIDATO VALUES (1, 1, 2, 1, 'CANDIDATO 1 PL CAMARA ANTIOQUIA');
INSERT INTO CANDIDATO VALUES (3, 0, 2, 1, 'VOTO AL LOGO - CR CAMARA ANTIOQUIA');
INSERT INTO CANDIDATO VALUES (3, 1, 2, 1, 'CANDIDATO 1 CR CAMARA ANTIOQUIA');

-- CANDIDATOS CAMARA CUNDINAMARCA (ID_DEPARTAMENTO = 2)
-- El candidato #1 de PL en Cundi es DISTINTO al #1 de PL en Antioquia
INSERT INTO CANDIDATO VALUES (1, 0, 2, 2, 'VOTO AL LOGO - PL CAMARA CUNDINAMARCA');
INSERT INTO CANDIDATO VALUES (1, 1, 2, 2, 'CANDIDATO 1 PL CAMARA CUNDINAMARCA');

COMMIT;


-- ============================================================
-- FASE 2: FUNCION FN_TOTAL_VALIDOS_PARTIDO
-- ============================================================
-- Recibe el ID de un partido y un departamento.
-- Retorna la suma de todos los votos obtenidos por ese partido
-- sumando candidatos del 0 al 100 (incluye voto al logo).
-- Para Senado pasar p_id_departamento = 0.
-- ============================================================

CREATE OR REPLACE FUNCTION FN_TOTAL_VALIDOS_PARTIDO (
    p_id_partido      IN NUMBER,
    p_id_departamento IN NUMBER
) RETURN NUMBER
IS
    v_total NUMBER := 0;
BEGIN
    SELECT NVL(SUM(rm.VOTOS), 0)
      INTO v_total
      FROM RESULTADO_MESA rm
      JOIN CANDIDATO c
        ON  c.ID_PARTIDO       = rm.ID_PARTIDO
        AND c.NUMERO_CANDIDATO = rm.NUMERO_CANDIDATO
        AND c.ID_CORPORACION   = rm.ID_CORPORACION
        AND c.ID_DEPARTAMENTO  = rm.ID_DEPARTAMENTO
     WHERE rm.ID_PARTIDO       = p_id_partido
       AND rm.ID_DEPARTAMENTO  = p_id_departamento
       AND rm.NUMERO_CANDIDATO BETWEEN 0 AND 100;

    RETURN v_total;

EXCEPTION
    WHEN NO_DATA_FOUND THEN
        RETURN 0;
    WHEN OTHERS THEN
        RAISE_APPLICATION_ERROR(-20001,
            'FN_TOTAL_VALIDOS_PARTIDO - Error inesperado: ' || SQLERRM);
END FN_TOTAL_VALIDOS_PARTIDO;
/


-- ============================================================
-- FASE 3: PROCEDIMIENTO PRC_REGISTRAR_ESCRUTINIO
-- ============================================================
-- Inserta los resultados de una mesa.
-- Manejo de excepciones:
--   - DUP_VAL_ON_INDEX : registro duplicado para la misma mesa
--   - OTHERS           : cualquier error inesperado (ROLLBACK)
-- ============================================================

CREATE OR REPLACE PROCEDURE PRC_REGISTRAR_ESCRUTINIO (
    -- Datos del resultado de candidato
    p_id_mesa          IN RESULTADO_MESA.ID_MESA%TYPE,
    p_id_partido       IN RESULTADO_MESA.ID_PARTIDO%TYPE,
    p_numero_candidato IN RESULTADO_MESA.NUMERO_CANDIDATO%TYPE,
    p_id_corporacion   IN RESULTADO_MESA.ID_CORPORACION%TYPE,
    p_id_departamento  IN RESULTADO_MESA.ID_DEPARTAMENTO%TYPE,
    p_votos            IN RESULTADO_MESA.VOTOS%TYPE,
    -- Datos de votos técnicos (pasar NULL si no aplica)
    p_votos_blanco      IN VOTOS_TECNICOS.VOTOS_BLANCO%TYPE      DEFAULT NULL,
    p_votos_nulos       IN VOTOS_TECNICOS.VOTOS_NULOS%TYPE       DEFAULT NULL,
    p_votos_no_marcados IN VOTOS_TECNICOS.VOTOS_NO_MARCADOS%TYPE DEFAULT NULL
)
IS
    -- Excepcion de usuario para duplicado de mesa
    ex_duplicado EXCEPTION;
    PRAGMA EXCEPTION_INIT(ex_duplicado, -1);  -- ORA-00001: unique constraint violated

    v_existe NUMBER := 0;
BEGIN
    -- -------------------------------------------------------
    -- Insertar resultado de candidato (incluyendo candidato 0)
    -- -------------------------------------------------------
    INSERT INTO RESULTADO_MESA (
        ID_MESA,
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO,
        VOTOS
    ) VALUES (
        p_id_mesa,
        p_id_partido,
        p_numero_candidato,
        p_id_corporacion,
        p_id_departamento,
        p_votos
    );

    -- -------------------------------------------------------
    -- Insertar votos técnicos si se proporcionan
    -- -------------------------------------------------------
    IF p_votos_blanco IS NOT NULL THEN
        INSERT INTO VOTOS_TECNICOS (
            ID_MESA,
            ID_CORPORACION,
            VOTOS_BLANCO,
            VOTOS_NULOS,
            VOTOS_NO_MARCADOS
        ) VALUES (
            p_id_mesa,
            p_id_corporacion,
            NVL(p_votos_blanco,      0),
            NVL(p_votos_nulos,       0),
            NVL(p_votos_no_marcados, 0)
        );
    END IF;

    COMMIT;
    DBMS_OUTPUT.PUT_LINE('OK: Escrutinio registrado para mesa ' || p_id_mesa);

EXCEPTION
    WHEN ex_duplicado THEN
        ROLLBACK;
        RAISE_APPLICATION_ERROR(-20002,
            'ERROR: Ya existe un registro para la mesa ' || p_id_mesa ||
            ', partido ' || p_id_partido ||
            ', candidato ' || p_numero_candidato ||
            '. Operacion cancelada.');

    WHEN OTHERS THEN
        ROLLBACK;
        RAISE_APPLICATION_ERROR(-20003,
            'PRC_REGISTRAR_ESCRUTINIO - Error inesperado: ' || SQLERRM);

END PRC_REGISTRAR_ESCRUTINIO;
/


-- ============================================================
-- FASE 4: TRIGGER TRG_AUDITA_VOTOS
-- ============================================================
-- Tipo: AFTER UPDATE en RESULTADO_MESA (FOR EACH ROW)
-- Registra en AUDITORIA_VOTOS:
--   - Usuario Oracle activo (USER)
--   - Fecha y hora del cambio (SYSDATE)
--   - Valor anterior (:OLD.VOTOS)
--   - Valor nuevo   (:NEW.VOTOS)
--   - Identificadores completos de la fila modificada
-- Solo audita si el valor de votos efectivamente cambio.
-- ============================================================

CREATE OR REPLACE TRIGGER TRG_AUDITA_VOTOS
AFTER UPDATE OF VOTOS ON RESULTADO_MESA
FOR EACH ROW
WHEN (OLD.VOTOS <> NEW.VOTOS)   -- solo si el valor realmente cambia
BEGIN
    INSERT INTO AUDITORIA_VOTOS (
        ID_AUDITORIA,
        USUARIO,
        FECHA_HORA,
        ID_MESA,
        ID_PARTIDO,
        NUMERO_CANDIDATO,
        ID_CORPORACION,
        ID_DEPARTAMENTO,
        VOTOS_ANTERIOR,
        VOTOS_NUEVO
    ) VALUES (
        SEQ_AUDITORIA.NEXTVAL,
        USER,
        SYSDATE,
        :OLD.ID_MESA,
        :OLD.ID_PARTIDO,
        :OLD.NUMERO_CANDIDATO,
        :OLD.ID_CORPORACION,
        :OLD.ID_DEPARTAMENTO,
        :OLD.VOTOS,
        :NEW.VOTOS
    );
END TRG_AUDITA_VOTOS;
/


-- ============================================================
-- BLOQUE DE PRUEBAS
-- ============================================================

-- Activar salida de DBMS_OUTPUT en SQL Developer:
-- Ver > Salida DBMS o ejecutar: SET SERVEROUTPUT ON

SET SERVEROUTPUT ON;

-- --- PRUEBA 1: Registrar votos Senado - mesa 1 (PL) ---
BEGIN
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 0, 1, 0, 150);  -- logo PL
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 1, 1, 0, 80);   -- candidato 1 PL
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 2, 1, 0, 60);   -- candidato 2 PL
    PRC_REGISTRAR_ESCRUTINIO(1, 2, 0, 1, 0, 200);  -- logo PC
    PRC_REGISTRAR_ESCRUTINIO(1, 2, 1, 1, 0, 120);  -- candidato 1 PC
END;
/

-- --- PRUEBA 2: Votos técnicos de mesa 1 (Senado) ---
BEGIN
    -- Se pasa un candidato ficticio (0,1,1,0) y ademas los votos tecnicos
    PRC_REGISTRAR_ESCRUTINIO(
        p_id_mesa          => 1,
        p_id_partido       => 1,
        p_numero_candidato => 0,
        p_id_corporacion   => 1,
        p_id_departamento  => 0,
        p_votos            => 0,       -- ya insertado; esto fallara por duplicado
        p_votos_blanco      => 10,
        p_votos_nulos       => 5,
        p_votos_no_marcados => 3
    );
EXCEPTION
    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE('Votos tecnicos: ' || SQLERRM);
END;
/

-- Insertar votos tecnicos directamente (sin duplicar resultado)
INSERT INTO VOTOS_TECNICOS VALUES (1, 1, 10, 5, 3);
COMMIT;

-- --- PRUEBA 3: Cámara Antioquia - mesa 1 ---
BEGIN
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 0, 2, 1, 95);   -- logo PL Ant
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 1, 2, 1, 55);   -- candidato 1 PL Ant
    PRC_REGISTRAR_ESCRUTINIO(1, 3, 0, 2, 1, 110);  -- logo CR Ant
    PRC_REGISTRAR_ESCRUTINIO(1, 3, 1, 2, 1, 70);   -- candidato 1 CR Ant
END;
/

-- --- PRUEBA 4: Funcion de consolidacion ---
DECLARE
    v_total_senado NUMBER;
    v_total_camara NUMBER;
BEGIN
    v_total_senado := FN_TOTAL_VALIDOS_PARTIDO(1, 0);  -- PL Senado (nacional)
    v_total_camara := FN_TOTAL_VALIDOS_PARTIDO(1, 1);  -- PL Camara Antioquia

    DBMS_OUTPUT.PUT_LINE('Total votos PL Senado    : ' || v_total_senado);
    DBMS_OUTPUT.PUT_LINE('Total votos PL Cam Ant   : ' || v_total_camara);
END;
/

-- --- PRUEBA 5: Disparar el trigger de auditoria ---
UPDATE RESULTADO_MESA
   SET VOTOS = 999
 WHERE ID_MESA           = 1
   AND ID_PARTIDO        = 1
   AND NUMERO_CANDIDATO  = 1
   AND ID_CORPORACION    = 1
   AND ID_DEPARTAMENTO   = 0;

COMMIT;

-- Verificar auditoria
SELECT * FROM AUDITORIA_VOTOS;

-- --- PRUEBA 6: Provocar error de duplicado controlado ---
BEGIN
    PRC_REGISTRAR_ESCRUTINIO(1, 1, 0, 1, 0, 50);  -- ya existe → debe lanzar error
EXCEPTION
    WHEN OTHERS THEN
        DBMS_OUTPUT.PUT_LINE('Excepcion capturada: ' || SQLERRM);
END;
/


-- ============================================================
-- CONSULTA DE VERIFICACION GENERAL
-- ============================================================

SELECT
    m.NUMERO_MESA,
    p.SIGLA                                     AS PARTIDO,
    c.NOMBRE_CANDIDATO,
    rm.NUMERO_CANDIDATO,
    co.TIPO_CORPORACION,
    NVL(d.NOMBRE, 'NACIONAL')                   AS DEPARTAMENTO,
    rm.VOTOS
FROM RESULTADO_MESA rm
JOIN MESA        m  ON m.ID_MESA          = rm.ID_MESA
JOIN CANDIDATO   c  ON c.ID_PARTIDO       = rm.ID_PARTIDO
                   AND c.NUMERO_CANDIDATO = rm.NUMERO_CANDIDATO
                   AND c.ID_CORPORACION   = rm.ID_CORPORACION
                   AND c.ID_DEPARTAMENTO  = rm.ID_DEPARTAMENTO
JOIN PARTIDO     p  ON p.ID_PARTIDO       = rm.ID_PARTIDO
JOIN CORPORACION co ON co.ID_CORPORACION  = rm.ID_CORPORACION
LEFT JOIN DEPARTAMENTO d
       ON d.ID_DEPARTAMENTO = rm.ID_DEPARTAMENTO
          AND rm.ID_DEPARTAMENTO > 0
ORDER BY co.TIPO_CORPORACION, p.SIGLA, rm.NUMERO_CANDIDATO;