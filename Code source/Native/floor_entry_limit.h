#ifndef LID_FLOOR_ENTRY_LIMIT_R391_H
#define LID_FLOOR_ENTRY_LIMIT_R391_H
#include "floor_pair.h"
/* Door allowance only. This never changes the Death Bag or escalator policy. */
static unsigned lid_floor_entry_capacity(const LidFloorTarget*p){
    unsigned n=p&&p->received>36?p->received-36:0;
    return n>0x7fffffffu?0x7fffffffu:n;
}
static int lid_floor_entry_active(const LidFloorTarget*p){
    return p&&p->schema==2&&p->entry_limits&&p->enabled&&p->goal==40;
}
static int lid_floor_entry_key(const unsigned short*text,unsigned units){
    static const char normal[]="HAZAMA_DEATHBAG_MAX";
    static const char vip[]="HAZAMA_DEATHBAG_MAX_VIP";
    const char*key=units==sizeof(normal)?normal:units==sizeof(vip)?vip:0;
    if(!text||!key)return 0;
    for(unsigned i=0;i<units;i++)if(text[i]!=(unsigned char)key[i])return 0;
    return 1;
}
#endif
