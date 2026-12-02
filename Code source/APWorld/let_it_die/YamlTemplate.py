"""Exact user template for LET IT DIE; no AP core files are edited."""
from functools import lru_cache, wraps
from pathlib import Path
from copy import deepcopy
import hashlib
import pkgutil

GAME = 'LET IT DIE'
TEMPLATE_SHA256 = 'be086a4a68c970abdc8ba4e50fb17c1b0d7239d51eb15e723d5ec289a5d655f3'

@lru_cache(maxsize=1)
def template_bytes():
    raw=pkgutil.get_data(__package__,'Default.yaml')
    if raw is None or hashlib.sha256(raw).hexdigest()!=TEMPLATE_SHA256:
        raise ValueError('LET IT DIE default YAML identity')
    return raw

def option_defaults():
    import yaml
    document=yaml.safe_load(template_bytes())
    if document.get('game')!=GAME or not isinstance(document.get(GAME),dict):
        raise ValueError('LET IT DIE default YAML schema')
    return deepcopy(document[GAME])

def install():
    import Options
    original=Options.generate_yaml_templates
    if getattr(original,'_let_it_die_exact_yaml',False):
        return

    @wraps(original)
    def generate_yaml_templates(target_folder,generate_hidden=True):
        # Native generation remains authoritative for other worlds, presets,
        # filters and errors. Only replace our emitted DEFAULT template.
        result=original(target_folder,generate_hidden)
        from worlds.AutoWorld import AutoWorldRegister
        world=AutoWorldRegister.world_types.get(GAME)
        if world is not None and (generate_hidden or not world.hidden):
            path=Path(target_folder)/(Options.get_file_safe_name(GAME)+'.yaml')
            if path.is_file():
                path.write_bytes(template_bytes())
        return result

    generate_yaml_templates._let_it_die_exact_yaml=True
    Options.generate_yaml_templates=generate_yaml_templates
