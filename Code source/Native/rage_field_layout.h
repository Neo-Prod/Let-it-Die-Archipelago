#ifndef LID_RAGE_FIELD_LAYOUT_R393_H
#define LID_RAGE_FIELD_LAYOUT_R393_H
#include <stdint.h>
#include "progression_events.h"
#include "rage_policy.h"
/* Resolve named UE fields, never infer an address from the old common layout.
   No game calls, allocations, hooks or repository/save writes. */
typedef struct LidRageFields {
    void*pawn_class;void*common_class;
    unsigned pawn_extent,common_extent,base,total,maximum,stock,fraction,ready;
} LidRageFields;
static BYTE*lid_rage_class(void*object,const char*owner,const LidEventOps*o){
    if(!object||!o||!o->readable(object,0x58))return 0;
    BYTE*c=*(BYTE**)((BYTE*)object+0x50);
    for(unsigned n=0;c&&n<32;n++){
        if(!o->readable(c,0x8c))return 0;
        if(o->name_is(c,owner))return c;c=*(BYTE**)(c+0x78);
    }return 0;
}
static int lid_rage_property(void*p,void*owner,const char*type,unsigned width,unsigned extent,unsigned*out,const LidEventOps*o){
    if(!out||!p||!owner||!lid_event_class_is(p,type,o)||!o->readable(p,0xb8)||*(void**)((BYTE*)p+0x40)!=owner)return 0;
    unsigned dim=*(unsigned*)((BYTE*)p+0x68),size=*(unsigned*)((BYTE*)p+0x6c),at=*(unsigned*)((BYTE*)p+0x94);
    if(dim!=1||size!=width||!width||!extent||extent>1048576||at>extent||width>extent-at||(at&3))return 0;
    *out=at;return 1;
}
static int lid_rage_struct(void*p,const char*name,void**out,unsigned*extent,const LidEventOps*o){
    if(!p||!out||!extent||!o->readable(p,0xb8))return 0;
    BYTE*s=*(BYTE**)((BYTE*)p+0xb0);
    if(!s||!lid_event_class_is(s,"ScriptStruct",o)||!o->readable(s,0x8c)||!o->name_is(s,name))return 0;
    unsigned n=*(unsigned*)(s+0x88);if(n<4||n>65536)return 0;
    *out=s;*extent=n;return 1;
}
static BYTE*lid_rage_struct_field(void*structure,const char*name,const char*type,const LidEventOps*o){
    if(!structure||!o->readable(structure,0x88))return 0;
    BYTE*p=*(BYTE**)((BYTE*)structure+0x80),*found=0;unsigned visited=0;
    while(p){
        if(++visited>512||!o->readable(p,0x68))return 0;
        if(o->name_is(p,name)){if(found||!lid_event_class_is(p,type,o))return 0;found=p;}
        p=*(BYTE**)(p+0x60);
    }return found;
}
static int lid_rage_field(void*object,void*owner,const char*name,const char*type,unsigned width,unsigned extent,unsigned*out,const LidEventOps*o){
    void*p=lid_event_field(object,name,type,o);
    return lid_rage_property(p,owner,type,width,extent,out,o)&&*out>=0x58;
}
static int lid_rage_fields_valid(const LidRageFields*m){
    if(!m||m->ready!=1||!m->pawn_class||!m->common_class||m->pawn_extent<0x5c||m->pawn_extent>1048576||
       m->common_extent<0x5c||m->common_extent>1048576||m->base<0x58||(m->base&3)||m->base>m->pawn_extent-4)return 0;
    unsigned at[4]={m->total,m->maximum,m->stock,m->fraction};
    for(unsigned i=0;i<4;i++){
        if(at[i]<0x58||(at[i]&3)||at[i]>m->common_extent-4)return 0;
        /* SHA762E: native carry cone uses common+4ce0/+4ce4. The legacy
           three-field write area must never be treated as Rage again. */
        if(at[i]>=0x4cdc&&at[i]<0x4ce8)return 0;
        for(unsigned j=0;j<i;j++)if(at[i]==at[j])return 0;
    }return 1;
}
static int lid_rage_fields_bind(void*pawn,void*common,const LidEventOps*o,LidRageFields*out){
    LidRageFields m={0};unsigned body_at,total_at,body_size,total_size,chara_at,chara_size,gauge_at;
    void*body_struct=0,*total_struct=0,*chara_struct=0;BYTE*body_prop,*total_prop,*chara_prop,*gauge_prop;
    if(!out||!o||!o->readable||!o->name_is||!o->executable||pawn==common)return 0;
    BYTE*pc=lid_rage_class(pawn,"BrgPawn_BaseNative",o),*cc=lid_rage_class(common,"BrgCommonPawn_CustomCharaNative",o);
    if(!pc||!cc||!o->readable(pawn,0x58)||!o->readable(common,0x58))return 0;
    m.pawn_class=*(void**)((BYTE*)pawn+0x50);m.common_class=*(void**)((BYTE*)common+0x50);
    if(!o->readable(m.pawn_class,0x8c)||!o->readable(m.common_class,0x8c))return 0;
    m.pawn_extent=*(unsigned*)((BYTE*)m.pawn_class+0x88);m.common_extent=*(unsigned*)((BYTE*)m.common_class+0x88);
    body_prop=lid_event_field(pawn,"mBodyStatus","StructProperty",o);
    total_prop=lid_event_field(common,"mTotalStatus","StructProperty",o);
    if(!lid_rage_struct(body_prop,"BrgCharaStatus",&body_struct,&body_size,o)||
       !lid_rage_struct(total_prop,"BrgTotalStatus",&total_struct,&total_size,o)||
       !lid_rage_property(body_prop,pc,"StructProperty",body_size,m.pawn_extent,&body_at,o)||body_at<0x58||
       !lid_rage_property(total_prop,cc,"StructProperty",total_size,m.common_extent,&total_at,o)||total_at<0x58)return 0;
    chara_prop=lid_rage_struct_field(total_struct,"CharaStatus","StructProperty",o);
    if(!lid_rage_struct(chara_prop,"BrgCharaStatus",&chara_struct,&chara_size,o)||chara_struct!=body_struct||chara_size!=body_size||
       !lid_rage_property(chara_prop,total_struct,"StructProperty",chara_size,total_size,&chara_at,o))return 0;
    gauge_prop=lid_rage_struct_field(body_struct,"SkillMoveGaugeMax","IntProperty",o);
    if(!lid_rage_property(gauge_prop,body_struct,"IntProperty",4,body_size,&gauge_at,o))return 0;
    m.base=body_at+gauge_at;m.total=total_at+chara_at+gauge_at;
    if(!lid_rage_field(common,cc,"mSkillMoveGaugeStockMax","IntProperty",4,m.common_extent,&m.maximum,o)||
       !lid_rage_field(common,cc,"mSkillMoveGaugeStockNum","IntProperty",4,m.common_extent,&m.stock,o)||
       !lid_rage_field(common,cc,"mSkillMoveGaugeRate","FloatProperty",4,m.common_extent,&m.fraction,o))return 0;
    m.ready=1;if(!lid_rage_fields_valid(&m))return 0;*out=m;return 1;
}
/* Validate all five addresses before writing any. The capacity/charge policy is
   unchanged. A failure is -1 and leaves both objects completely untouched. */
static int lid_rage_fields_apply(const LidRageFields*m,void*pawn,void*common,int target,
                                 const LidEventOps*o,int(*writable)(const void*,size_t),int*out_stock){
    if(!lid_rage_fields_valid(m)||!pawn||!common||pawn==common||!o||!o->readable||!writable||
       !o->readable(pawn,0x58)||!o->readable(common,0x58)||
       *(void**)((BYTE*)pawn+0x50)!=m->pawn_class||*(void**)((BYTE*)common+0x50)!=m->common_class)return -1;
    uintptr_t bases[5]={(uintptr_t)pawn,(uintptr_t)common,(uintptr_t)common,(uintptr_t)common,(uintptr_t)common};
    unsigned offsets[5]={m->base,m->total,m->maximum,m->stock,m->fraction};void*addresses[5];
    for(unsigned i=0;i<5;i++){
        if(bases[i]>UINTPTR_MAX-offsets[i]-4)return -1;
        uintptr_t address=bases[i]+offsets[i];addresses[i]=(void*)address;
        if((address&3)||!o->readable(addresses[i],4)||!writable(addresses[i],4))return -1;
        for(unsigned j=0;j<i;j++){
            uintptr_t other=(uintptr_t)addresses[j];
            if(address<=other?other-address<4:address-other<4)return -1;
        }
    }
    int changed=lid_rage_apply(target,addresses[0],addresses[1],addresses[2],addresses[3],addresses[4]);
    if(out_stock)*out_stock=*(int*)addresses[3];return changed;
}
#endif
