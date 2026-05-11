import json
from src.models import TenantSettlement
from src.manager import Manager

def test_total_due_pln_equals_total_apartment_costs():
    with open("data/bills.json", "r") as f:
        bills = json.load(f)
    with open("data/tenants.json", "r") as f:
        tenants = json.load(f)
    suma_rachunkow = sum(b["amount_pln"] for b in bills if b["apartment"]=="apart_polanka")
    suma_czynszow = sum(t["rent_pln"] for t in tenants.values() if t["apartment"]=="apart.polanka")
    
    assert suma_czynszow>=suma_rachunkow
    
def test_get_tax_calc():
    manager = Manager()
    podatek = manager.get_tax(2025, 1, 0.085)
    assert podatek == 638

def test_check_deposits_verif():
    manager = Manager()
    bledne_kaucje = manager.check_deposits()
    assert len(bledne_kaucje)==3
    assert "tenant-1" in bledne_kaucje

