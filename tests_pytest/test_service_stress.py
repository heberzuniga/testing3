import sqlite3, pytest
from src.service import VehicleService
@pytest.mark.parametrize("n",[10,100,500])
def test_bulk_inserts_and_count(n):
    conn = sqlite3.connect(":memory:"); svc = VehicleService(conn)
    for i in range(n): svc.register_vehicle("Brand", f"Model-{i}", 2020)
    items = svc.inventory(); assert len(items)==n; conn.close()