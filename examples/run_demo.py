import sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from pv_ev.cli import main
if __name__=="__main__":
    main(["--config","examples/dhaka_station.json","--out","results"])
