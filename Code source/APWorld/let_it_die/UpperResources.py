"""Master-derived natural41-50chest quotas and ordinary Purple faction metals."""
import hashlib,json,pkgutil
from functools import lru_cache

DATA_HASH='09b11a7eaca34717a56171666ed3410a1143c20204aacd77ad2cceb63fba83b0'

@lru_cache(maxsize=1)
def data():
    raw=pkgutil.get_data(__package__,'UpperResources.json')
    if raw is None or hashlib.sha256(raw).hexdigest()!=DATA_HASH:
        raise ValueError('Upper resource catalogue identity')
    result=json.loads(raw)
    if result['schema']!=1 or result['rotation']!='4HMA' or len(result['metals'])!=4:
        raise ValueError('Upper resource catalogue schema')
    return result
