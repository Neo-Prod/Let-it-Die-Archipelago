"""Optional session policy for the native 51F destination menu.

Unlocks are recorded by the native combat-completion observer, never by visits
or AP item counts. This companion does not alter the check catalogue or saves.
"""
import os,struct,tempfile
from pathlib import Path

POLICY='tengoku_travel_policy.bin'
def checksum(raw):
    value=2166136261
    for byte in raw:value=((value^byte)*16777619)&0xffffffff
    return value
def encode(context,goal):
    context.validate()
    if type(goal)is not int or goal not in (10,20,30,40,51,*range(101,452,50)):
        raise ValueError('Tengoku travel goal')
    raw=bytearray(160);raw[:8]=b'LIDTRP01'
    struct.pack_into('<IIIIQ',raw,8,1,160,context.pid,context.client_pid,context.birth)
    raw[32:48]=context.nonce;raw[48:80]=context.run;raw[80:112]=context.config;raw[112:128]=context.writer
    struct.pack_into('<II',raw,128,goal,int(goal>=51))
    struct.pack_into('<I',raw,156,checksum(raw[:156]));return bytes(raw)
def publish(directory,context,goal):
    """Bridge-only atomic publication; failure is isolated by the caller."""
    raw=encode(context,goal);path=Path(directory)/POLICY
    fd,temp=tempfile.mkstemp(prefix='.tengoku-travel-',suffix='.tmp',dir=path.parent)
    try:
        with os.fdopen(fd,'wb')as stream:
            stream.write(raw);stream.flush();os.fsync(stream.fileno())
        os.replace(temp,path)
    finally:
        if os.path.exists(temp):os.unlink(temp)
