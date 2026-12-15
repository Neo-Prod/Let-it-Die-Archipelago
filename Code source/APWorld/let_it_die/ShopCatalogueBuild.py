"""Frozen catalogue provenance is distinct from the active executable build.

The eight source master tables retain their original data across the
F33/6cf/762E compatibility chain (Research/Diagnostics/Build_762E_R371/masters_audit.json).
Keep original JSON provenance/digests; never relabel old evidence as new.
Live protocol and executable checks still require the current runtime SHA.
"""
from .CheckWire import GAME

SOURCE_GAME='f33e91e6e8d58566bfabad8d01cd0486586a0d43fe1c58e65fc6485a417bddfd'
CURRENT_GAME='81221dd8d356cd9e7de4b902b2b8b13398669b45998599a5243d12c966384648'

def catalogue_build_valid(data):
    return (type(data) is dict and type(data.get('schema')) is int
        and data['schema']==1 and data.get('game_sha256')==SOURCE_GAME
        and GAME.hex()==CURRENT_GAME)
