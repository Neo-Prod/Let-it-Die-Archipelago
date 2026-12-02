"""Versioned public band-option names; native wire/catalogue names stay stable."""
RENAME = {'hazama_hater_checks': 'tengoku_hater_checks', 'hazama_hater_check_chance': 'tengoku_hater_check_chance', 'hazama_hater_pity': 'tengoku_hater_pity', 'tengoku_hater_checks': 'tengokumon_hater_checks', 'tengoku_red_chest_checks': 'tengokumon_red_chest_checks', 'tengoku_silver_chest_checks': 'tengokumon_silver_chest_checks', 'tengoku_gold_chest_checks': 'tengokumon_gold_chest_checks'}
REVERSE = {value:key for key,value in RENAME.items()}

def option_names_schema(tracker):
    if type(tracker)is not dict:
        raise ValueError('LET IT DIE tracker option names schema')
    schema=tracker.get('band_option_names_schema',0)
    if type(schema)is not int or schema not in (0,1):
        raise ValueError('Unsupported band option names schema')
    return schema

def band_options(tracker):
    schema=option_names_schema(tracker)
    options=tracker.get('options')
    if type(options)is not dict:
        raise ValueError('LET IT DIE tracker options are incomplete')
    if schema:
        if set(options)&(set(RENAME)-set(REVERSE)):
            raise ValueError('Mixed old/new band option names')
        return dict(options)
    if set(options)&(set(REVERSE)-set(RENAME)):
        raise ValueError('Mixed old/new band option names')
    # One pass is essential: old tengoku_hater_checks means the UPPER quota.
    result={RENAME.get(name,name):value for name,value in options.items()}
    if len(result)!=len(options):
        raise ValueError('Mixed old/new band option names')
    return result

def option_names_for_slot(options,schema):
    if type(schema)is not int or schema not in (0,1):
        raise ValueError('Unsupported band option names schema')
    return dict(options)if schema else {REVERSE.get(name,name):value for name,value in options.items()}
