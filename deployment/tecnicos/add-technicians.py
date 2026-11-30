"""Add the technician registry and three explicitly synthetic demo technicians.

Run on Apps after copying this file to /home/ubuntu/digitalfix/deployment.
Does not change existing technicians or any order.
"""
from pathlib import Path
import oracledb

root=Path(__file__).resolve().parent
cfg={k:v.strip().strip("'\"") for line in (root.parent/'digitalfix-infra/apps/.env').read_text().splitlines()
     if '=' in line and not line.lstrip().startswith('#') for k,v in [line.split('=',1)]}
with oracledb.connect(user=cfg['CATALOG_DB_USERNAME'],password=cfg['CATALOG_DB_PASSWORD'],dsn=cfg['DB_URL'].split('@//',1)[1]) as con:
    with con.cursor() as cur:
        cur.execute("select count(*) from user_tables where table_name='TECNICOS_CATALOGO'")
        if not cur.fetchone()[0]:
            cur.execute('''CREATE TABLE tecnicos_catalogo (
                id VARCHAR2(100 CHAR) PRIMARY KEY,
                nombre VARCHAR2(150 CHAR) NOT NULL,
                email VARCHAR2(254 CHAR) NOT NULL,
                activo NUMBER(1) NOT NULL CHECK (activo IN (0,1)))''')
        for n in range(1,4):
            cur.execute('''MERGE INTO tecnicos_catalogo t
                USING (SELECT :id id, :nombre nombre, :email email FROM dual) s
                ON (t.id=s.id)
                WHEN NOT MATCHED THEN INSERT (id,nombre,email,activo)
                VALUES (s.id,s.nombre,s.email,1)''',
                id=f'tecnico-{n:02}',nombre=f'Técnico demo {n:02}',email=f'tecnico{n:02}@example.test')
    con.commit()
print('Technician table ready; missing demo rows added without overwriting existing records')
