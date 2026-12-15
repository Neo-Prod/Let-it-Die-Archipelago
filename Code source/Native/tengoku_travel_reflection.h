#ifndef LID_TENGOKU_TRAVEL_REFLECTION_R361_H
#define LID_TENGOKU_TRAVEL_REFLECTION_R361_H
#include "floor_reflection.h"
typedef struct LidTravelBool {unsigned offset,mask;} LidTravelBool;
typedef struct LidTravelMeta {
    void*game_class;void*ui_class;void*stage_class;void*simple_class;void*tengoku_class;void*battle_class;
    unsigned game_ui,game_stage,game_event,game_manager,ui_simple,ui_tengoku,stage_floor,stage_area;
    unsigned simple_ui,simple_index,simple_units,tengoku_selected,battle_state,battle_target;
    LidTravelBool simple_cancel,battle_open;
    unsigned start_enable_mask,start_input_mask;
    void*tengoku_start;void*simple_tick;void*trigger_enable;
    LidFloorLayout initialize,add,caption,start,wait;
    void*access_tick;void*end_proc;unsigned ui_flags,ui_controller,controller_input,game_touch,game_userdata;
    LidTravelBool simple_end,simple_cancel_request,manager_closed;
} LidTravelMeta;
static int lid_travel_bool(void*object,const char*name,LidTravelBool*out){
    void*p=lid_event_field(object,name,"BoolProperty",&g_progress_event_ops);unsigned at;
    if(!p||!readable_range(p,0xb4)||!lid_floor_field(object,name,"BoolProperty",4,&at,&g_progress_event_ops))return 0;
    unsigned mask=*(unsigned*)((BYTE*)p+0xb0);if(!mask||(mask&(mask-1)))return 0;out->offset=at;out->mask=mask;return 1;
}
static int lid_travel_bool_get(void*object,const LidTravelBool*p){
    return object&&readable_range((BYTE*)object+p->offset,4)&&(*(unsigned*)((BYTE*)object+p->offset)&p->mask)!=0;
}
static int lid_travel_function(void*object,const char*name,const char*const*names,const char*const*types,const unsigned*widths,unsigned count,LidFloorLayout*out){
    if(count)return lid_floor_function(object,name,names,types,widths,count,out,&g_progress_event_ops);
    void*f=lid_event_find(object,name,&g_progress_event_ops);
    if(!f||!readable_range(f,0xe6)||*(unsigned short*)((BYTE*)f+0xe2)||*(void**)((BYTE*)f+0x80))return 0;
    *out=(LidFloorLayout){0};out->function=f;return 1;
}
static int lid_travel_script(const LidFloorLayout*p){return p->function&&readable_range(p->function,0xd4)&&!(*(unsigned*)((BYTE*)p->function+0xd0)&0x400);}
/* Script bool parameters may share one word. Respect their reflected masks
   instead of assuming two independent UBOOL words. */
static int lid_travel_start_layout(void*object,LidFloorLayout*out,unsigned*masks){
    LidFloorLayout f={0};unsigned found=0,visits=0;BYTE*p;
    f.function=lid_event_find(object,"Start",&g_progress_event_ops);
    if(!f.function||!readable_range(f.function,0xe6)||!lid_travel_script(&f))return 0;
    f.size=*(unsigned short*)((BYTE*)f.function+0xe2);
    if(f.size<4||f.size>256||*(unsigned*)((BYTE*)f.function+0x88)<f.size)return 0;
    p=*(BYTE**)((BYTE*)f.function+0x80);
    while(p){
        if(++visits>128||!readable_range(p,0xb4))return 0;
        uint64_t flags=*(uint64_t*)(p+0x70);
        if(flags&0x80){
            unsigned i=progress_event_name_is(p,"inEnableCancel")?0:progress_event_name_is(p,"inPlayerInputDisable")?1:2;
            if(i==2||(found&(1u<<i))||(flags&0x500)||!lid_floor_property(p,"BoolProperty",4,f.size,f.offset+i,&g_progress_event_ops))return 0;
            masks[i]=*(unsigned*)(p+0xb0);if(!masks[i]||(masks[i]&(masks[i]-1)))return 0;found|=1u<<i;
        }p=*(BYTE**)(p+0x60);
    }
    if(found!=3)return 0;
    if(f.offset[0]==f.offset[1]){if(masks[0]&masks[1])return 0;}
    else if(f.offset[0]<f.offset[1]+4&&f.offset[1]<f.offset[0]+4)return 0;
    *out=f;return 1;
}
static int lid_travel_event(void*object,const LidFloorLayout*p,BYTE*parameters){
    if(!object||!p||!p->function||!readable_range(object,0x58)||!lid_event_class_is(p->function,"Function",&g_progress_event_ops))return 0;
    void**vt=*(void***)object;if(!vt||!readable_range(vt,0x220)||!executable_ptr(g_progress_event_exe,vt[0x218/8]))return 0;
    ((LidProcessEvent)vt[0x218/8])(object,p->function,p->size?parameters:0,0);return 1;
}
static void*lid_travel_object(void*object,unsigned offset){return object&&readable_range((BYTE*)object+offset,8)?*(void**)((BYTE*)object+offset):0;}
static int lid_travel_wide(const wchar_t*p,const wchar_t*expected,unsigned cap){
    unsigned n=0;while(n<cap&&expected[n])n++;if(n==cap||!p||!readable_range(p,(size_t)(n+1)*2))return 0;
    for(unsigned i=0;i<=n;i++)if(p[i]!=expected[i])return 0;return 1;
}
static int lid_travel_string(const RawFString*p,const wchar_t*text,unsigned cap){
    return p&&floor_native_string_valid(p)&&p->num>0&&(unsigned)p->num<=cap&&lid_travel_wide(p->data,text,cap)&&p->num==(int)lid_wcslen(text)+1;
}
static unsigned lid_travel_current(const LidTravelMeta*m,void*stage){
    if(!stage||!readable_range(stage,0x58)||*(void**)((BYTE*)stage+0x50)!=m->stage_class||
       !readable_range((BYTE*)stage+m->stage_floor,16)||!readable_range((BYTE*)stage+m->stage_area,16))return 0;
    RawFString*f=(RawFString*)((BYTE*)stage+m->stage_floor),*a=(RawFString*)((BYTE*)stage+m->stage_area);
    if(!floor_native_string_valid(f)||!floor_native_string_valid(a))return 0;
    unsigned floor=lid_travel_floor((const uint16_t*)f->data,(unsigned)f->num);
    const wchar_t*area=floor==51?L"HVN_AREA_000":floor%5==0?L"HVN_AREA_017":L"HVN_AREA_016";
    return floor&&lid_travel_string(a,area,16)?floor:0;
}
static int lid_travel_node(void*frame,void*object,const char*owner,const char*name){
    if(!frame||!readable_range(frame,0x3c)||*(void**)((BYTE*)frame+0x1c)!=object)return 0;
    BYTE*f=*(BYTE**)((BYTE*)frame+0x14);
    return lid_event_class_is(f,"Function",&g_progress_event_ops)&&readable_range(f,0xd4)&&!(*(unsigned*)(f+0xd0)&0x400)&&
        progress_event_name_is(f,name)&&progress_event_name_is(*(void**)(f+0x40),owner);
}
static int lid_travel_prepare(LidTravelMeta*out,void*game,void*ui,void*stage,void*simple,void*tengoku,void*battle){
    static const char*text_names[]={"InName"};static const char*text_types[]={"StrProperty"};static const unsigned text_widths[]={16};
    static const char*caption_names[]={"inCaption"};
    static const char*wait_names[]={"WaitTime","WaitNextState"};static const char*wait_types[]={"FloatProperty","IntProperty"};static const unsigned wait_widths[]={4,4};
    LidTravelMeta m={0};unsigned start_masks[2]={0};
#define TR_FIELD(object,name,type,width,member) if(!lid_floor_field(object,name,type,width,&m.member,&g_progress_event_ops))return 0
    if(!out||!lid_floor_is_a(game,"BrgGameInfo",&g_progress_event_ops)||!lid_floor_is_a(ui,"BrgUIManager",&g_progress_event_ops)||
       !lid_floor_is_a(stage,"BrgStageManager",&g_progress_event_ops)||!lid_floor_is_a(simple,"BrgUIMenu_Simple",&g_progress_event_ops)||
       !lid_floor_is_a(tengoku,"BrgUIMenu_TengokuMenu",&g_progress_event_ops)||!lid_floor_is_a(battle,"BrgClosedAreaBattleEvent",&g_progress_event_ops))return 0;
    TR_FIELD(game,"mUIManager","ObjectProperty",8,game_ui);TR_FIELD(game,"mStageManager","ObjectProperty",8,game_stage);
    TR_FIELD(game,"mClosedAreaBattleEvent","ObjectProperty",8,game_event);TR_FIELD(game,"mClosedAreaBattleManager","ObjectProperty",8,game_manager);
    TR_FIELD(ui,"mSimpleMenu","ObjectProperty",8,ui_simple);TR_FIELD(ui,"mTengokuMenu","ObjectProperty",8,ui_tengoku);
    TR_FIELD(stage,"mCurrentFloorId","StrProperty",16,stage_floor);TR_FIELD(stage,"mCurrentAreaId","StrProperty",16,stage_area);
    TR_FIELD(simple,"mUIManager","ObjectProperty",8,simple_ui);TR_FIELD(simple,"mSelectIndex","IntProperty",4,simple_index);
    TR_FIELD(simple,"mSelectUnit","ArrayProperty",16,simple_units);TR_FIELD(tengoku,"mSelectedIndex","IntProperty",4,tengoku_selected);
    TR_FIELD(battle,"mState","ByteProperty",1,battle_state);TR_FIELD(battle,"mTargetEscalatorVolume","ObjectProperty",8,battle_target);
#undef TR_FIELD
    if(!lid_travel_bool(simple,"mCancel",&m.simple_cancel)||!lid_travel_bool(battle,"mIsOpened",&m.battle_open)||
       !lid_travel_function(simple,"Initialize",0,0,0,0,&m.initialize)||!lid_travel_script(&m.initialize)||
       !lid_travel_function(simple,"AddUnit",text_names,text_types,text_widths,1,&m.add)||!lid_travel_script(&m.add)||
       !lid_travel_function(simple,"SetCaption",caption_names,text_types,text_widths,1,&m.caption)||!lid_travel_script(&m.caption)||
       !lid_travel_start_layout(simple,&m.start,start_masks)||
       !lid_travel_function(tengoku,"StartWait",wait_names,wait_types,wait_widths,2,&m.wait))return 0;
    if(!readable_range(m.wait.function,0xf8)||!(*(unsigned*)((BYTE*)m.wait.function+0xd0)&0x400)||*(unsigned short*)((BYTE*)m.wait.function+0xd4))return 0;
    m.tengoku_start=lid_event_find(tengoku,"StartTengokuMenu",&g_progress_event_ops);m.simple_tick=lid_event_find(simple,"Tick",&g_progress_event_ops);
    if(!m.tengoku_start||!m.simple_tick)return 0;
    m.start_enable_mask=start_masks[0];m.start_input_mask=start_masks[1];
    m.game_class=*(void**)((BYTE*)game+0x50);m.ui_class=*(void**)((BYTE*)ui+0x50);m.stage_class=*(void**)((BYTE*)stage+0x50);
    m.simple_class=*(void**)((BYTE*)simple+0x50);m.tengoku_class=*(void**)((BYTE*)tengoku+0x50);m.battle_class=*(void**)((BYTE*)battle+0x50);*out=m;return 1;
}
static int lid_travel_prepare_entry(LidTravelMeta*m,void*game,void*ui,void*simple){
    void*controller,*manager,*flags;unsigned at;
    if(!m||!lid_floor_field(ui,"mPlayerCtrlCustomChara","ObjectProperty",8,&m->ui_controller,&g_progress_event_ops)||
       !(controller=lid_travel_object(ui,m->ui_controller))||
       !lid_floor_field(controller,"PlayerInput","ObjectProperty",8,&m->controller_input,&g_progress_event_ops)||
       !lid_floor_field(game,"mTouchEscalatorVolume","ObjectProperty",8,&m->game_touch,&g_progress_event_ops)||
       !lid_floor_field(game,"mUserData","ObjectProperty",8,&m->game_userdata,&g_progress_event_ops)||
       !lid_travel_bool(simple,"mEnd",&m->simple_end)||!lid_travel_bool(simple,"mCancelRequest",&m->simple_cancel_request)||
       !(manager=lid_travel_object(game,m->game_manager))||!lid_travel_bool(manager,"mIsClosed",&m->manager_closed)||
       !(m->access_tick=lid_event_find(ui,"EnableAccessTick",&g_progress_event_ops))||
       !(m->end_proc=lid_event_find(manager,"EndClosedAreaBattleProc",&g_progress_event_ops)))return 0;
    flags=lid_event_field(ui,"mEnableAccessFlag","ByteProperty",&g_progress_event_ops);
    if(!flags||!readable_range(flags,0x98)||*(unsigned*)((BYTE*)flags+0x68)!=49||*(unsigned*)((BYTE*)flags+0x6c)!=1)return 0;
    at=*(unsigned*)((BYTE*)flags+0x94);
    void*cls=*(void**)((BYTE*)ui+0x50);
    if(!readable_range(cls,0x8c)||at<0x58||at>*(unsigned*)((BYTE*)cls+0x88)||49>*(unsigned*)((BYTE*)cls+0x88)-at)return 0;
    m->ui_flags=at;return 1;
}
#endif
