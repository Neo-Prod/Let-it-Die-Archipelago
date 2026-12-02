#ifndef LID_TENGOKU_TRAVEL_RUNTIME_R361_H
#define LID_TENGOKU_TRAVEL_RUNTIME_R361_H
#include "tengoku_travel_reflection.h"
#include "tengoku_travel_handoff.h"
/* Gameplay-only observers. All original native calls run exactly once; no
   general VM dispatch hook, native save rewrite or world-object polling. */
typedef void(WINAPI*LidTravelExec)(void*,void*,void*);
typedef uint64_t(WINAPI*LidTravelResolve)(void*,void*,const wchar_t*,const wchar_t*,const wchar_t*);
static Hook g_travel_wait_hook,g_travel_collision_hook,g_travel_resolve_hook;
static LidTravelExec g_travel_wait_original,g_travel_collision_original;
static LidTravelResolve g_travel_resolve_original;
static LidTravelMeta g_travel_meta;
static Hook g_travel_input_hook,g_travel_end_hook;
static LidTravelExec g_travel_input_original,g_travel_end_original;
typedef void(WINAPI*LidTravelTick)(void*,float);
static LidTravelTick g_travel_tick_original;
/* Only our allocated Simple object uses this table. Never patch the shared
   Base.execTick: the validated title integration already owns that entry.
   Keep the copy for DLL lifetime so a stale, unrooted menu stays callable. */
static void**g_travel_tick_source;static void*g_travel_tick_table[514];
static LidTravelPermit g_travel_permit;
static R15Context g_travel_menu_context;
static LidFloorMeta g_travel_gate_meta;
static unsigned g_travel_direct,g_travel_resume,g_travel_entry_serial;
static void*g_travel_game;static void*g_travel_volume;static void*g_travel_input;
static int lid_travel_gate(void*,void*,void*,void*,void**);
static void WINAPI lid_travel_input_exec(void*,void*,void*);
static void WINAPI lid_travel_tick_owned(void*,float);
static void WINAPI lid_travel_end_exec(void*,void*,void*);
static void(WINAPI*g_travel_error_set)(DWORD);
static unsigned g_travel_installed,g_travel_busy,g_travel_attempts,g_travel_selected=52,g_travel_count;
static uint64_t g_travel_next;static unsigned g_travel_destinations[41];
/* Owned menu remains GC-rooted by UIManager.mSimpleMenu. Cached identities
   are compared to current roots before any dereference, never used as roots. */
static void*g_travel_menu;static void*g_travel_parent;static void*g_travel_ui;
/* R366: bounded event diagnostics only. No polling, game-state mutation or
   script-name lookup on unrelated native callbacks. */
static unsigned g_travel_trace_seen[4],g_travel_route_traces;
static unsigned g_travel_wait_calls,g_travel_start_calls,g_travel_collision_calls,g_travel_enable_calls;
static void lid_travel_trace(unsigned channel,unsigned step,unsigned value){
    if(channel>=4||step>=32)return;unsigned bit=1u<<step;
    if(__atomic_fetch_or(&g_travel_trace_seen[channel],bit,__ATOMIC_RELAXED)&bit)return;
    char line[160];size_t at=0;line[0]=0;
    append_ascii(line,sizeof(line),&at,"AP TENGOKU TRACE R369: channel=");append_dec(line,sizeof(line),&at,channel);
    append_ascii(line,sizeof(line),&at," step=");append_dec(line,sizeof(line),&at,step);
    append_ascii(line,sizeof(line),&at," value=");append_dec(line,sizeof(line),&at,value);line[at]=0;log_ascii(line);
}
static int lid_travel_ready(void){
    R15Context current;
    return g_progress_event_exe&&g_ap_mode_active&&g_get_tid&&g_get_tid()==g_checks_diag.owner&&checks_session()&&
        __atomic_load_n(&g_checks_delivery.state,__ATOMIC_ACQUIRE)==R26_ACTIVE&&!__atomic_load_n(&g_checks_delivery.stop,__ATOMIC_ACQUIRE)&&
        __atomic_load_n(&g_checks_delivery.travel.state,__ATOMIC_ACQUIRE)==1&&g_checks_delivery.travel.enabled&&
        r25_host_context(&g_progress_host,&current)&&r15_same_context(&current,&g_checks_delivery.queue.context);
}
static int lid_travel_roots(void**game,void**ui,void**stage){
    LidTravelMeta*m=&g_travel_meta;void*g=progress_native_game(g_progress_event_exe);
    if(!g||!readable_range(g,0x58)||*(void**)((BYTE*)g+0x50)!=m->game_class)return 0;
    void*u=lid_travel_object(g,m->game_ui),*s=lid_travel_object(g,m->game_stage);
    if(!u||!s||!readable_range(u,0x58)||!readable_range(s,0x58)||*(void**)((BYTE*)u+0x50)!=m->ui_class||*(void**)((BYTE*)s+0x50)!=m->stage_class)return 0;
    *game=g;*ui=u;*stage=s;return 1;
}
static int lid_travel_resume(void*tengoku,int next){
    BYTE parameters[256]={0};LidFloorLayout*p=&g_travel_meta.wait;
    lid_memcpy(parameters+p->offset[1],&next,4);return lid_travel_event(tengoku,p,parameters);
}
static int lid_travel_add_text(void*menu,const LidFloorLayout*function,const wchar_t*text){
    BYTE parameters[256]={0};RawFString string={(wchar_t*)text,(int)lid_wcslen(text)+1,(int)lid_wcslen(text)+1};
    lid_memcpy(parameters+function->offset[0],&string,16);return lid_travel_event(menu,function,parameters);
}
static int lid_travel_tick_bind(void*menu){
    if(!readable_range(menu,8)||!progress_native_writable(menu,8))return 0;
    void**source=*(void***)menu;
    if(!source)return 0;
    if(g_travel_tick_source){if(source!=g_travel_tick_source)return 0;}
    else{
        /* Preserve vptr[-1] metadata and every executable slot to the first
           non-code entry. Refuse an unterminated or too-short table. All
           reads are bounded; no guessed class length or code allocation. */
        if(!readable_range(source-1,8))return 0;
        unsigned count=0;
        while(count<512&&readable_range(source+count,8)&&
              executable_ptr(g_progress_event_exe,source[count]))count++;
        if(count<=0x2b8/8||count==512||!readable_range(source+count,8))return 0;
        lid_memcpy(g_travel_tick_table,source-1,(size_t)(count+1)*8);
        g_travel_tick_original=(LidTravelTick)source[0x2b8/8];
        g_travel_tick_table[1+0x2b8/8]=(void*)lid_travel_tick_owned;
        g_travel_tick_source=source;
    }
    *(void***)menu=g_travel_tick_table+1;return 1;
}
static void lid_travel_tick_unbind(void*menu){
    if(readable_range(menu,8)&&*(void***)menu==g_travel_tick_table+1&&progress_native_writable(menu,8))
        *(void***)menu=g_travel_tick_source;
}
static int lid_travel_menu_start(void*parent,void*ui){
    LidTravelMeta*m=&g_travel_meta;BYTE*image=g_progress_event_exe;void*log;
    if(g_travel_menu&&(g_travel_ui!=ui||lid_travel_object(ui,m->ui_simple)!=g_travel_menu||(!g_travel_direct&&lid_travel_object(ui,m->ui_tengoku)!=g_travel_parent))){
        /* A world/UI reset removed our GC root. Forget identities without
           touching the former objects, then allow the new entry normally. */
        g_travel_menu=g_travel_parent=g_travel_ui=0;g_travel_count=0;g_travel_selected=52;
    }
    if(lid_travel_object(ui,m->ui_simple)||g_travel_menu||!progress_native_writable((BYTE*)ui+m->ui_simple,8)||
       !readable_range(image+0x2813d20,8)||(log=*(void**)(image+0x2813d20))==0){lid_travel_trace(0,1,0);return 0;}
    unsigned choices[41],n=lid_travel_choices(g_checks_delivery.travel.goal,__atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),choices);
    if(!n){lid_travel_trace(0,2,0);return 0;}
    void*menu=((void*(WINAPI*)(void*,void*,uint64_t,uint64_t,void*,void*,void*,void*))(image+0x1666c0))(m->simple_class,ui,0,0,0,log,0,0);
    if(!menu||!readable_range(menu,0x58)||*(void**)((BYTE*)menu+0x50)!=m->simple_class||*(void**)((BYTE*)menu+0x40)!=ui){lid_travel_trace(0,3,0);return 0;}
    *(void**)((BYTE*)ui+m->ui_simple)=menu; /* GC root before Initialize can allocate. */
    if(!lid_travel_event(menu,&m->initialize,0)||lid_travel_object(menu,m->simple_ui)!=ui){lid_travel_trace(0,4,0);goto failed;}
    for(unsigned i=0;i<n;i++){
        wchar_t label[48];lid_memcpy(label,L"Floor ",14);append_dec_w(label,48,choices[i]);
        if(!lid_travel_add_text(menu,&m->add,label)){lid_travel_trace(0,5,i);goto failed;}
    }
    if(!lid_travel_add_text(menu,&m->caption,L"Archipelago - Tengoku destination")){lid_travel_trace(0,6,0);goto failed;}
    if(!readable_range((BYTE*)menu+m->simple_units,16)){lid_travel_trace(0,7,0);goto failed;}
    RawArray*a=(RawArray*)((BYTE*)menu+m->simple_units);if(a->num!=(int)n||a->max<a->num||!a->data){lid_travel_trace(0,8,n);goto failed;}
    if(!lid_travel_tick_bind(menu)){lid_travel_trace(0,11,0);goto failed;}
    g_travel_menu=menu;g_travel_parent=parent;g_travel_ui=ui;g_travel_count=n;
    for(unsigned i=0;i<n;i++)g_travel_destinations[i]=choices[i];
    BYTE parameters[256]={0};unsigned yes=m->start_enable_mask;
    lid_memcpy(parameters+m->start.offset[0],&yes,4);
    if(g_travel_direct){unsigned input=0;lid_memcpy(&input,parameters+m->start.offset[1],4);
        input|=m->start_input_mask;lid_memcpy(parameters+m->start.offset[1],&input,4);}
    /* Direct entry lets Simple own input through its normal state4 cleanup. */
    if(lid_travel_event(menu,&m->start,parameters)){lid_travel_trace(0,9,n);return 1;}
    lid_travel_trace(0,10,0);
    g_travel_menu=g_travel_parent=g_travel_ui=0;g_travel_count=0;
failed:
    lid_travel_tick_unbind(menu);
    if(lid_travel_object(ui,m->ui_simple)==menu)*(void**)((BYTE*)ui+m->ui_simple)=0;return 0;
}
#include "tengoku_travel_progress.h"
#include "tengoku_travel_departure.h"
static int lid_travel_menu_complete(void*menu,void*ui,int force_cancel){
    LidTravelMeta*m=&g_travel_meta;
    if(!g_travel_direct||menu!=g_travel_menu||ui!=g_travel_ui||!g_travel_count||
       lid_travel_object(ui,m->ui_simple)!=menu||!lid_travel_bool_get(menu,&m->simple_end)||
       !readable_range((BYTE*)menu+m->simple_index,4)||!progress_native_writable((BYTE*)ui+m->ui_simple,8))return 0;
    unsigned index=*(unsigned*)((BYTE*)menu+m->simple_index);
    int cancel=force_cancel||lid_travel_bool_get(menu,&m->simple_cancel)||index>=g_travel_count;
    unsigned destination=cancel?52:g_travel_destinations[index];
    if(!cancel&&!lid_travel_allowed(g_checks_delivery.travel.goal,__atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),destination))cancel=1;
    /* Simple's state4 already re-enabled native player input and set mEnd.
       Do not detach it at StartWait(4), which precedes that native cleanup. */
    lid_travel_tick_unbind(menu);*(void**)((BYTE*)ui+m->ui_simple)=0;
    g_travel_selected=cancel?52:destination;g_travel_resume=0;
    g_travel_menu=g_travel_parent=0;g_travel_count=0;
    int departed=0;
    if(!cancel){void*game,*current_ui,*stage;
        if(lid_travel_roots(&game,&current_ui,&stage)&&game==g_travel_game&&current_ui==ui)
            departed=lid_travel_depart_native(game,ui,stage,g_travel_volume,destination);
    }
    g_travel_direct=0;
    if(cancel||!departed){(void)lid_travel_permit_clear(&g_travel_permit);g_travel_departure=0;g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;}
    char line[144];size_t at=0;line[0]=0;append_ascii(line,sizeof(line),&at,"AP TENGOKU TRAVEL R369: menu finished; cancel=");append_dec(line,sizeof(line),&at,cancel);
    append_ascii(line,sizeof(line),&at," destination=");append_dec(line,sizeof(line),&at,g_travel_selected);append_ascii(line,sizeof(line),&at," native_activated=");append_dec(line,sizeof(line),&at,departed);line[at]=0;log_ascii(line);return 1;
}
static void WINAPI lid_travel_wait_exec(void*self,void*frame,void*result){
    /* Diagnostic-only compatibility observer. Actual entry uses interact. */
    g_travel_wait_original(self,frame,result);__atomic_fetch_add(&g_travel_wait_calls,1,__ATOMIC_RELAXED);
}
/* Recognize the complete five-frame success chain, not generic collisions or
   the threshold-based ordinary Hater battle counter. */
static int lid_travel_battle_scope(void*volume,void*frame,void*game){
    LidTravelMeta*m=&g_travel_meta;void*battle=lid_travel_object(game,m->game_event),*manager=lid_travel_object(game,m->game_manager);
    if(!battle||!manager||!readable_range(battle,0x58)||*(void**)((BYTE*)battle+0x50)!=m->battle_class||
       !lid_floor_is_a(volume,"BrgVolume_Escalator",&g_progress_event_ops)||!lid_floor_is_a(manager,"BrgClosedAreaBattleManager",&g_progress_event_ops)||
       !readable_range((BYTE*)battle+m->battle_state,1)||*((BYTE*)battle+m->battle_state)!=7||!lid_travel_bool_get(battle,&m->battle_open)||
       lid_travel_object(battle,m->battle_target)!=volume){lid_travel_trace(2,1,battle&&readable_range((BYTE*)battle+m->battle_state,1)?*((BYTE*)battle+m->battle_state):255);return 0;}
    LidTravelBool enabled;if(!lid_travel_bool(volume,"bCollideActors",&enabled)||!lid_travel_bool_get(volume,&enabled)){lid_travel_trace(2,2,0);return 0;}
    unsigned at,type;if(!lid_floor_field(volume,"mEscalatorTargetPoint","ObjectProperty",8,&at,&g_progress_event_ops)){lid_travel_trace(2,3,0);return 0;}
    void*point=lid_travel_object(volume,at);
    if(!point||!lid_floor_field(point,"mType","ByteProperty",1,&type,&g_progress_event_ops)||!readable_range((BYTE*)point+type,1)||*((BYTE*)point+type)!=0){lid_travel_trace(2,4,0);return 0;}
    static const char*classes[]={"BrgDynamicTriggerVolume","BrgVolume_Escalator","BrgClosedAreaBattleManager","BrgClosedAreaBattleManager","BrgClosedAreaBattleEvent"};
    static const char*names[]={"SetEnable","SetToEnable","SetEnableUpEscalatorVolumeInner","SetEnableUpEscalatorVolume","EventTick"};
    void*objects[]={volume,volume,manager,manager,battle};void*seen[5];
    for(unsigned i=0;i<5;i++){
        if(!lid_travel_node(frame,objects[i],classes[i],names[i])){lid_travel_trace(2,8+i,0);return 0;}
        for(unsigned j=0;j<i;j++)if(seen[j]==frame)return 0;seen[i]=frame;
        frame=*(void**)((BYTE*)frame+0x34);
    }return 1;
}
static void WINAPI lid_travel_collision_exec(void*self,void*frame,void*result){
    /* Legacy observer forwards unchanged; arena events no longer grant. */
    g_travel_collision_original(self,frame,result);__atomic_fetch_add(&g_travel_collision_calls,1,__ATOMIC_RELAXED);
}
static uint64_t WINAPI lid_travel_resolve(void*self,void*out,const wchar_t*floor,const wchar_t*area,const wchar_t*unit){
    uintptr_t caller=(uintptr_t)__builtin_return_address(0);
    uint64_t result=g_travel_resolve_original(self,out,floor,area,unit);DWORD error=g_win.GetLastError();
    /* This is the native request thread. Never call owner/world/reflection
       helpers here. Queue context is immutable after release initialization. */
    if(!g_travel_installed||!(result&255)||caller!=(uintptr_t)g_progress_event_exe+0x1214781||
       __atomic_load_n(&g_checks_delivery.state,__ATOMIC_ACQUIRE)!=R26_ACTIVE||
       __atomic_load_n(&g_checks_delivery.stop,__ATOMIC_ACQUIRE)||
       __atomic_load_n(&g_checks_delivery.travel.state,__ATOMIC_ACQUIRE)!=1||!g_checks_delivery.travel.enabled||
       !lid_travel_wide(floor,L"HVN_FLR_0001",16)||!lid_travel_wide(area,L"HVN_AREA_000",16)||
       !lid_travel_wide(unit,L"HEAVEN_GOAL_V01",32)||!readable_range(out,48)||!progress_native_writable(out,16))goto end;
    RawFString*values=out;
    if(!lid_travel_string(values,L"HVN_FLR_0002",16)||!lid_travel_string(values+1,L"HVN_AREA_016",16)||!lid_travel_string(values+2,L"D0",8))goto end;
    unsigned destination=52;
    if(!lid_travel_permit_take(&g_travel_permit,&g_checks_delivery.queue.context,
        __atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE),g_checks_delivery.travel.goal,
        __atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),&destination))goto end;
    if(destination!=52){uint16_t id[13];if(!lid_travel_floor_id(destination,id))goto end;
        ((void(WINAPI*)(RawFString*,const uint16_t*))(g_progress_event_exe+0x19870))(values,id);}
    char line[128];size_t at=0;line[0]=0;append_ascii(line,sizeof(line),&at,"AP TENGOKU TRAVEL R369: request permit consumed; destination=");append_dec(line,sizeof(line),&at,destination);line[at]=0;log_ascii(line);
end:g_travel_error_set(error);return result;
}

/* Cold, actual button interaction only; not a scene/timer scan. */
static int lid_travel_gate(void*input,void*game,void*ui,void*stage,void**out){
    LidTravelMeta*m=&g_travel_meta;void*controller=lid_travel_object(ui,m->ui_controller);
    if(!controller||lid_travel_object(controller,m->controller_input)!=input||
       !readable_range((BYTE*)ui+m->ui_flags,49)||lid_travel_current(m,stage)!=51)return 0;
    BYTE*flags=(BYTE*)ui+m->ui_flags;if(!flags[16])return 0;
    for(unsigned i=0;i<16;i++)if(flags[i])return 0; /* same leading access as native */
    void*volume=lid_travel_object(game,m->game_touch);LidFloorMeta*p=&g_travel_gate_meta;
    if(!volume||!lid_floor_is_a(volume,"BrgVolume_Escalator",&g_progress_event_ops))return 0;
    if(!p->ready||p->game_class!=m->game_class||p->stage_class!=m->stage_class||
       p->volume_class!=*(void**)((BYTE*)volume+0x50))
        if(!lid_floor_prepare_meta(p,game,stage,volume,&g_progress_event_ops))return 0;
    void*point=lid_travel_object(volume,p->target);
    if(!point||!readable_range((BYTE*)point+p->type,1)||*((BYTE*)point+p->type)!=0)return 0;
    wchar_t outer[256];BYTE parameters[256]={0};
    if(!floor_native_outer_name(volume,outer,256))return 0;
    RawFString name={outer,(int)lid_wcslen(outer)+1,(int)lid_wcslen(outer)+1};
    lid_memcpy(parameters+p->unit.offset[0],&name,16);
    /* Own metadata: the optional 1..40 Floor guard may never have initialized
       its global cache in an advanced template starting directly at51. */
    if(!readable_range(p->unit.function,0xf8)||!(*(unsigned*)((BYTE*)p->unit.function+0xd0)&0x400)||
       *(unsigned short*)((BYTE*)p->unit.function+0xd4)||
       *(void**)((BYTE*)p->unit.function+0xf0)!=g_progress_event_exe+0x100bb00||
       !lid_travel_event(stage,&p->unit,parameters))return 0;
    RawFString*unit=(RawFString*)(parameters+p->unit.offset[1]);
    int normal=*(unsigned*)(parameters+p->unit.offset[2])==1&&lid_travel_string(unit,L"HEAVEN_GOAL_V01",32);
    floor_native_string_free(unit);if(normal)*out=volume;return normal;
}
static void WINAPI lid_travel_input_exec(void*self,void*frame,void*result){
    g_travel_input_original(self,frame,result);DWORD error=g_win.GetLastError();
    /* UE3 UBOOL preserves native button masks (16/32), not only C bool1.
       Three one-time observations on accepted presses; no world reads. */
    if(g_travel_installed&&!g_travel_busy&&result&&*(unsigned*)result&&g_get_tid&&g_get_tid()==g_checks_diag.owner){
        lid_travel_trace(1,18,*(unsigned*)result);
        if(readable_range(frame,0x24))
            lid_travel_trace(1,*(void**)((BYTE*)frame+0x14)==g_travel_meta.access_tick?19:20,1);
    }
    if(!g_travel_installed||g_travel_busy||!result||!readable_range(frame,0x24)||
       *(void**)((BYTE*)frame+0x14)!=g_travel_meta.access_tick||
       (!g_travel_resume&&!*(unsigned*)result))goto end;
    if(!lid_travel_ready()){
        if(g_get_tid&&g_get_tid()==g_checks_diag.owner&&(g_travel_resume||g_travel_departure)){
            g_travel_departure=0;g_travel_resume=g_travel_direct=0;(void)lid_travel_permit_clear(&g_travel_permit);
            g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;
        }goto end;
    }
    void*game,*ui,*stage,*volume;
    if(!lid_travel_roots(&game,&ui,&stage)||!lid_travel_node(frame,ui,"BrgUIManager","EnableAccessTick"))goto end;
    if(lid_travel_current(&g_travel_meta,stage)!=51){
        if(g_travel_resume||g_travel_departure){g_travel_departure=0;g_travel_resume=g_travel_direct=0;(void)lid_travel_permit_clear(&g_travel_permit);
            g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;}goto end;
    }
    if(g_travel_departure){
        /* No second activation or menu while the first native request starts.
           Timeout checked only on an actual interaction, never in an idle loop. */
        if(lid_travel_object(game,g_travel_meta.game_touch)!=g_travel_volume){
            g_travel_departure=0;(void)lid_travel_permit_clear(&g_travel_permit);
            g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;goto end;
        }
        if(game!=g_travel_game||ui!=g_travel_ui||self!=g_travel_input||
           !r15_same_context(&g_travel_menu_context,&g_checks_delivery.queue.context)||
           __atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE)!=g_travel_entry_serial||
           g_checks_delivery.disk.ops.clock()>=g_travel_departure_deadline){
            g_travel_departure=0;(void)lid_travel_permit_clear(&g_travel_permit);
            g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;
        }
        *(unsigned*)result=0;goto end;
    }
    lid_travel_trace(1,16,g_travel_resume);
    if(!lid_travel_gate(self,game,ui,stage,&volume)){
        lid_travel_trace(1,17,0);
        if(g_travel_resume){g_travel_resume=0;g_travel_direct=0;(void)lid_travel_permit_clear(&g_travel_permit);}
        goto end;
    }
    if(g_travel_resume){
        unsigned serial=__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE);
        if(game!=g_travel_game||ui!=g_travel_ui||volume!=g_travel_volume||self!=g_travel_input||serial!=g_travel_entry_serial||
           !r15_same_context(&g_travel_menu_context,&g_checks_delivery.queue.context)){
            g_travel_resume=0;g_travel_direct=0;(void)lid_travel_permit_clear(&g_travel_permit);goto end;
        }
        if(!lid_travel_permit_publish(&g_travel_permit,&g_checks_delivery.queue.context,serial,g_checks_delivery.travel.goal,
            __atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),g_travel_selected)){*(unsigned*)result=0;goto end;}
        g_travel_resume=0;g_travel_direct=0;g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;
        *(unsigned*)result=1;log_ascii("AP TENGOKU TRAVEL R369: one native upward interaction resumed.");goto end;
    }
    if(g_travel_menu){*(unsigned*)result=0;goto end;}
    if(!lid_travel_permit_clear(&g_travel_permit)){*(unsigned*)result=0;goto end;}
    g_travel_direct=1;g_travel_game=game;g_travel_volume=volume;g_travel_input=self;
    g_travel_menu_context=g_checks_delivery.queue.context;
    g_travel_entry_serial=__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE);
    g_travel_busy=1;
    __try{if(lid_travel_menu_start(self,ui)){*(unsigned*)result=0;log_ascii("AP TENGOKU TRAVEL R369: 51F native interact opened selector.");}
        else{g_travel_direct=0;g_travel_game=g_travel_volume=g_travel_input=0;}}
    __finally{g_travel_busy=0;}
end:g_travel_error_set(error);
}
static void WINAPI lid_travel_tick_owned(void*self,float delta){
    g_travel_tick_original(self,delta);DWORD error=g_win.GetLastError();
    if(!g_travel_installed||g_travel_busy||!g_travel_direct||self!=g_travel_menu||!g_get_tid||g_get_tid()!=g_checks_diag.owner)goto end;
    void*game,*ui,*stage;
    if(!lid_travel_roots(&game,&ui,&stage)||ui!=g_travel_ui||lid_travel_object(ui,g_travel_meta.ui_simple)!=self){
        g_travel_menu=g_travel_parent=g_travel_ui=g_travel_game=g_travel_volume=g_travel_input=0;
        g_travel_direct=g_travel_resume=g_travel_count=0;(void)lid_travel_permit_clear(&g_travel_permit);goto end;
    }
    int cancel=!lid_travel_ready()||game!=g_travel_game||lid_travel_current(&g_travel_meta,stage)!=51||
        !r15_same_context(&g_travel_menu_context,&g_checks_delivery.queue.context);
    if(!lid_travel_bool_get(self,&g_travel_meta.simple_end)){
        if(cancel&&progress_native_writable((BYTE*)self+g_travel_meta.simple_cancel_request.offset,4))
            *(unsigned*)((BYTE*)self+g_travel_meta.simple_cancel_request.offset)|=g_travel_meta.simple_cancel_request.mask;
        goto end;
    }
    g_travel_busy=1;__try{(void)lid_travel_menu_complete(self,ui,cancel);}__finally{g_travel_busy=0;}
end:g_travel_error_set(error);
}
static void WINAPI lid_travel_end_exec(void*self,void*frame,void*result){
    /* Checkpoints now require actual next-floor arrival or native return. */
    g_travel_end_original(self,frame,result);
}

static int lid_travel_install(void){
    BYTE*image=g_progress_event_exe;
    static const BYTE wait_prefix[25]={0x48,0x89,0x5c,0x24,0x18,0x48,0x89,0x74,0x24,0x20,0x57,0x48,0x83,0xec,0x20,0x48,0x8b,0x42,0x24,0x0f,0x57,0xc0,0x48,0x8b,0xf9};
    static const BYTE collision_prefix[18]={0x48,0x89,0x5c,0x24,0x18,0x55,0x56,0x57,0x48,0x83,0xec,0x20,0x8b,0x81,0xec,0,0,0};
    static const BYTE resolve_prefix[21]={0x40,0x55,0x53,0x56,0x57,0x41,0x54,0x41,0x55,0x41,0x56,0x41,0x57,0x48,0x8d,0xac,0x24,0xd8,0xfd,0xff,0xff};
    static const BYTE construct_prefix[16]={0x48,0x8b,0xc4,0x4c,0x89,0x40,0x18,0x57,0x41,0x54,0x41,0x56,0x48,0x83,0xec,0x70};
    static const BYTE assign_prefix[16]={0x48,0x89,0x5c,0x24,0x08,0x57,0x48,0x83,0xec,0x20,0x48,0x8b,0xd9,0x48,0x8b,0x09};
    static const BYTE resolver_call[5]={0xe8,0xdf,0x42,0xf3,0xff};
    if(!image||!readable_range(image+0x1666c0,16)||!lid_wire_equal(image+0x1666c0,construct_prefix,16)||
       !readable_range(image+0x19870,16)||!lid_wire_equal(image+0x19870,assign_prefix,16)||
       !readable_range(image+0x121477c,5)||!lid_wire_equal(image+0x121477c,resolver_call,5))return 0;
    /* R378: StartWait is owned by Momoka stock events. The former inline
       diagnostic only counted calls and made its strict stock prefix fail.
       Native selector entry/departure does not depend on that observer. */
    if(!hook_install(&g_travel_collision_hook,image+0x723790,(void*)lid_travel_collision_exec,collision_prefix,sizeof(collision_prefix)))goto failed;
    g_travel_collision_original=(LidTravelExec)g_travel_collision_hook.trampoline;
    if(!hook_install(&g_travel_resolve_hook,image+0x1148a60,(void*)lid_travel_resolve,resolve_prefix,sizeof(resolve_prefix)))goto failed;
    g_travel_resolve_original=(LidTravelResolve)g_travel_resolve_hook.trampoline;
    static const BYTE input_prefix[18]={0x48,0x89,0x5c,0x24,0x18,0x48,0x89,0x6c,0x24,0x20,0x56,0x57,0x41,0x56,0x48,0x83,0xec,0x20};
    static const BYTE end_prefix[18]={0x48,0x89,0x5c,0x24,0x08,0x57,0x48,0x83,0xec,0x20,0x48,0xff,0x42,0x24,0x48,0x8b,0x42,0x24};
    if(!hook_install(&g_travel_input_hook,image+0x10446e0,(void*)lid_travel_input_exec,input_prefix,sizeof(input_prefix)))goto failed;
    g_travel_input_original=(LidTravelExec)g_travel_input_hook.trampoline;
    if(!hook_install(&g_travel_end_hook,image+0x10689a0,(void*)lid_travel_end_exec,end_prefix,sizeof(end_prefix)))goto failed;
    g_travel_end_original=(LidTravelExec)g_travel_end_hook.trampoline;
    static const BYTE return_prefix[20]={0x40,0x57,0x48,0x83,0xec,0x40,0x48,0xc7,0x44,0x24,0x20,0xfe,0xff,0xff,0xff,0x48,0x89,0x5c,0x24,0x50};
    if(!hook_install(&g_travel_return_hook,image+0x106bcb0,(void*)lid_travel_return_exec,return_prefix,sizeof(return_prefix)))goto failed;
    g_travel_return_original=(LidTravelReturnExec)g_travel_return_hook.trampoline;
    g_travel_installed=1;log_ascii("AP TENGOKU TRAVEL R377: native selector, next-floor arrival and return-machine observers installed.");return 1;
failed:hook_remove(&g_travel_return_hook);hook_remove(&g_travel_end_hook);hook_remove(&g_travel_input_hook);hook_remove(&g_travel_resolve_hook);hook_remove(&g_travel_collision_hook);return 0;
}
static void lid_travel_boundary(DWORD owner){
    if(g_travel_installed||g_travel_attempts>=3||!owner||__atomic_load_n(&g_checks_delivery.travel.state,__ATOMIC_ACQUIRE)!=1||
       !g_checks_delivery.travel.enabled||!lid_travel_ready()||!g_checks_delivery.disk.ops.clock)return;
    uint64_t now=g_checks_delivery.disk.ops.clock();if(now<g_travel_next)return;g_travel_next=now+5000;
    BYTE*image=g_progress_event_exe;
    static const BYTE find_prefix[19]={0x40,0x55,0x56,0x57,0x41,0x54,0x41,0x55,0x41,0x56,0x41,0x57,0x48,0x81,0xec,0x80,0,0,0};
    if(!readable_range(image+0x28df848,4)||!readable_range(image+0x280937c,4)||*(unsigned*)(image+0x28df848)||*(unsigned*)(image+0x280937c))return;
    if(!readable_range(image+0x16cab0,19)||!lid_wire_equal(image+0x16cab0,find_prefix,19))return;
    ++g_travel_attempts;void*kernel=lid_find_module_ascii("kernel32.dll");
    if(!kernel||(g_travel_error_set=(void(WINAPI*)(DWORD))lid_get_export(kernel,"SetLastError"))==0)return;
    StaticFindObjectFn find=(StaticFindObjectFn)(image+0x16cab0);
    void*simple=find(0,(void*)(LONG_PTR)-1,L"BrgGame.Default__BrgUIMenu_Simple",0);
    void*tengoku=find(0,(void*)(LONG_PTR)-1,L"BrgGame.Default__BrgUIMenu_TengokuMenu",0);
    void*battle=find(0,(void*)(LONG_PTR)-1,L"BrgGame.Default__BrgClosedAreaBattleEvent",0);
    void*trigger=find(0,(void*)(LONG_PTR)-1,L"BrgGame.BrgDynamicTriggerVolume.SetEnable",0);
    void*game=progress_native_game(image);unsigned u,s;
    if(!game||!lid_floor_field(game,"mUIManager","ObjectProperty",8,&u,&g_progress_event_ops)||
       !lid_floor_field(game,"mStageManager","ObjectProperty",8,&s,&g_progress_event_ops)||
       !lid_travel_prepare(&g_travel_meta,game,lid_travel_object(game,u),lid_travel_object(game,s),simple,tengoku,battle)||
       !lid_travel_prepare_entry(&g_travel_meta,game,lid_travel_object(game,u),simple)||
       !lid_event_class_is(trigger,"Function",&g_progress_event_ops)||!readable_range(trigger,0xd4)||
       !progress_event_name_is(trigger,"SetEnable")||!progress_event_name_is(*(void**)((BYTE*)trigger+0x40),"BrgDynamicTriggerVolume")||
       (*(unsigned*)((BYTE*)trigger+0xd0)&0x400)){
        log_ascii("AP TENGOKU TRAVEL: optional selector binding refused; native travel and existing checks retained.");
        return;
    }
    g_travel_meta.trigger_enable=trigger;
    if(!lid_travel_install())log_ascii("AP TENGOKU TRAVEL: optional native profiles refused; vanilla travel retained.");
}
#endif
