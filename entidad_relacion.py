from database import db
from run import app
from sqlalchemy import inspect

with app.app_context():
    inspector = inspect(db.engine)

    print("=== TABLAS EN LA BASE DE DATOS ===\n")

    for table_name in inspector.get_table_names():
        print(f"📌 Tabla: {table_name}")
        print("-" * 40)

        # Columnas
        print("  Columnas:")
        for column in inspector.get_columns(table_name):
            print(f"   - {column['name']} ({column['type']})")

        # Primary Key
        pk = inspector.get_pk_constraint(table_name)
        print(f"  Primary Key: {pk.get('constrained_columns', [])}")

        # Foreign Keys
        fks = inspector.get_foreign_keys(table_name)
        if fks:
            print("  Foreign Keys:")
            for fk in fks:
                print(
                    f"   - {fk['constrained_columns']} → {fk['referred_table']}.{fk['referred_columns']}"
                )
        else:
            print("  Foreign Keys: ninguna")

        # Índices
        indexes = inspector.get_indexes(table_name)
        if indexes:
            print("  Índices:")
            for idx in indexes:
                print(f"   - {idx['name']} ({idx['column_names']})")

        print("\n")
