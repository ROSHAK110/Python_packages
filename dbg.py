#Příliš žluťoučký kůň úpěl ďábelské ó - PŘÍLIŠ ŽLUŤOUČKÝ KŮŇ ÚPĚL ĎÁBELSKÉ Ó
#/Users/robinvanicek/Documents/IDLE/Git/Python_packages
"""
Debug module to serve to find the way of python debug process
"""
######################################################################

def start_pck(name: str, doc: str, next_line="\n") -> None:
    print(f"Modul {name} ====START"
          f"{next_line}{doc}")

def end_pck(name: str) -> None:
    print(f"Modul {name} ====== STOP")

def start_module(name: str, doc: str, next_line="\n") -> None:
    print(f"Modul {name} ====START"
          f"{next_line}{doc}")

def stop_module(name: str) -> None:
    print(f"Modul {name} ====== STOP")