"""Change rank boundaries only in this run's dedicated AP master copy."""
from pathlib import Path
from . import TDM
from .MasterCompatibility import _open,_rows

def require_native(game_root,slot_data):
    config=TDM.from_slot(slot_data)
    if not config or not config['enabled']:return
    native=Path(game_root)/'Binaries/Win64/Archipelago/LetItDieArchipelago.dll'
    if not native.is_file()or not 1024<=native.stat().st_size<=16*1024*1024 or b'LID_TDM_THRESHOLDS_v1\0'not in native.read_bytes():
        raise RuntimeError('Install the matching TDM rank-threshold DLL before starting this TDM run.')

def apply_tdm_master_policy(destination_db,*,slot_directory,source_db,slot_data):
    config=TDM.from_slot(slot_data)
    if not config or not config['enabled']:return False
    destination=Path(destination_db).resolve(strict=True);directory=Path(slot_directory).resolve(strict=True);source=Path(source_db).resolve(strict=True)
    if destination.parent!=directory or destination.name!='masters.db'or directory.parent.name!='slots':raise ValueError('TDM master policy requires the dedicated AP slot copy')
    if destination==source or destination.samefile(source):raise ValueError('Original masters database is immutable')
    sql='SELECT id,idx,point_min,point_max FROM master_tdm_rank ORDER BY idx'
    with _open(source,True)as db:original=_rows(db,sql)
    if len(original)!=15 or any(row[0]!=TDM.RANK_IDS[i]or int(row[1])!=i or int(row[2])*2!=TDM.THRESHOLDS[i]for i,row in enumerate(original)):raise ValueError('Unknown original TDM rank boundaries')
    expected=[(row[0],str(i),str(TDM.THRESHOLDS[i]),str(int(row[3])if i==14 else int(row[3])*2))for i,row in enumerate(original)]
    with _open(destination)as db:
        current=_rows(db,sql)
        if current==expected:return False
        if current!=original:raise ValueError('Unexpected dedicated TDM rank boundaries')
        db.execute('BEGIN IMMEDIATE;')
        try:
            for name,index,minimum,maximum in expected:
                db.execute("UPDATE master_tdm_rank SET point_min="+minimum+',point_max='+maximum+" WHERE id='"+name+"' AND idx="+index+';')
            if _rows(db,sql)!=expected:raise ValueError('TDM rank boundary readback failed')
            db.execute('COMMIT;')
        except BaseException:
            db.execute('ROLLBACK;');raise
    return True
