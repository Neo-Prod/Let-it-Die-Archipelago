#ifndef LID_TENGOKU_TRAVEL_DEPARTURE_R376_H
#define LID_TENGOKU_TRAVEL_DEPARTURE_R376_H
/* Native EnableAccessTick case16 continuation, after our menu's own cleanup.
   No map-load/debug API, new hook, name-table scan, or transition retry loop. */
typedef struct LidTravelDeparture {
    void*game_class;void*ui_class;void*chunk_class;void*random_class;void*pawn_class;
    unsigned game_chunk,game_random,ui_pawn;
    LidFloorLayout chunk,save,capture,colors,reset;
    void*activate;unsigned size,offset[5],test_mask,return_mask;
    uint64_t event_name;
} LidTravelDeparture;
static LidTravelDeparture g_travel_departure_meta;
static unsigned g_travel_departure;
static uint64_t g_travel_departure_deadline;
static int lid_travel_departure_void(void*object,const char*name,LidFloorLayout*out){
    void*f=lid_event_find(object,name,&g_progress_event_ops);unsigned visits=0;
    if(!f||!readable_range(f,0xe6)||*(unsigned short*)((BYTE*)f+0xe2))return 0;
    /* A void script may have local properties, e.g. loading escalator colors.
       They are not parameters; ProcessEvent owns its local stack. */
    BYTE*p=*(BYTE**)((BYTE*)f+0x80);
    while(p){
        if(++visits>128||!readable_range(p,0x78)||(*(uint64_t*)(p+0x70)&0x480))return 0;
        p=*(BYTE**)(p+0x60);
    }
    *out=(LidFloorLayout){0};out->function=f;return 1;
}
static int lid_travel_departure_action(void*game,LidTravelDeparture*m){
    static const char*names[]={"RemoteEventName","InOriginator","InInstigator","bTest","ReturnValue"};
    static const char*types[]={"NameProperty","ObjectProperty","ObjectProperty","BoolProperty","BoolProperty"};
    static const unsigned widths[]={8,8,8,4,4};unsigned found=0,visits=0;
    m->activate=lid_event_find(game,"RemoteEventCheckActivate",&g_progress_event_ops);
    if(!m->activate||!readable_range(m->activate,0xe6)||(*(unsigned*)((BYTE*)m->activate+0xd0)&0x400))return 0;
    m->size=*(unsigned short*)((BYTE*)m->activate+0xe2);
    if(!m->size||m->size>256||*(unsigned*)((BYTE*)m->activate+0x88)<m->size)return 0;
    BYTE*p=*(BYTE**)((BYTE*)m->activate+0x80);
    while(p){
        if(++visits>128||!readable_range(p,0x98))return 0;
        uint64_t flags=*(uint64_t*)(p+0x70);
        if(flags&0x80){
            unsigned i=0;while(i<5&&!progress_event_name_is(p,names[i]))i++;
            if(i==5||(found&(1u<<i))||!lid_floor_property(p,types[i],widths[i],m->size,m->offset+i,&g_progress_event_ops))return 0;
            if((i==4)!=!!(flags&0x400))return 0;
            if(i>=3){
                if(!readable_range(p,0xb4))return 0;unsigned mask=*(unsigned*)(p+0xb0);
                if(!mask||(mask&(mask-1)))return 0;
                if(i==3)m->test_mask=mask;else m->return_mask=mask;
            }
            found|=1u<<i;
        }
        p=*(BYTE**)(p+0x60);
    }
    if(found!=31||*(unsigned short*)((BYTE*)m->activate+0xe4)!=m->offset[4])return 0;
    for(unsigned i=0;i<5;i++)for(unsigned j=i+1;j<5;j++){
        if(m->offset[i]>=m->offset[j]+widths[j]||m->offset[j]>=m->offset[i]+widths[i])continue;
        if(i!=3||j!=4||m->offset[i]!=m->offset[j]||(m->test_mask&m->return_mask))return 0;
    }
    return 1;
}
static int lid_travel_departure_prepare(LidTravelDeparture*out,void*game,void*ui){
    static const char*ret_names[]={"ReturnValue"};static const char*ret_types[]={"BoolProperty"};static const unsigned ret_width[]={4};
    static const BYTE prefix[]={0x40,0x55,0x56,0x57,0x41,0x54,0x41,0x55,0x41,0x56,0x41,0x57,0x48,0x81,0xec,0xd0,0x0c,0,0};
    LidTravelDeparture m={0};unsigned gc,gr,up;void*c,*r,*p;
    if(!lid_floor_field(game,"mChunkManager","ObjectProperty",8,&gc,&g_progress_event_ops)||
       !lid_floor_field(game,"mRandomGenerateLevelManager","ObjectProperty",8,&gr,&g_progress_event_ops)||
       !lid_floor_field(ui,"mPawnPlayerBase","ObjectProperty",8,&up,&g_progress_event_ops)||
       !(c=lid_travel_object(game,gc))||!(r=lid_travel_object(game,gr))||!(p=lid_travel_object(ui,up))||
       !lid_floor_is_a(c,"BrgChunkManagerInterface",&g_progress_event_ops)||
       !lid_floor_is_a(r,"BrgRandomGenerateLevelManager",&g_progress_event_ops)||
       !lid_floor_is_a(p,"BrgPawn_PlayerBase",&g_progress_event_ops)||
       !lid_travel_function(c,"CheckPreparedChunkForNextFloor",ret_names,ret_types,ret_width,1,&m.chunk)||
       !lid_travel_departure_void(r,"SaveMapMemory",&m.save)||
       !lid_travel_departure_void(r,"CaptureEscalatorColor",&m.capture)||
       !lid_travel_departure_void(r,"SetupLoadingEscalatorColors",&m.colors)||
       !lid_travel_departure_void(p,"ResetFloorState",&m.reset)||!lid_travel_departure_action(game,&m))return 0;
    BYTE*entry=g_progress_event_exe+0x1591a0;
    if(!readable_range(entry,sizeof(prefix))||!lid_wire_equal(entry,prefix,sizeof(prefix)))return 0;
    /* FName find-only: mode0 returns None if absent, never inserts a name. */
    ((void(WINAPI*)(uint64_t*,const wchar_t*,int,int,int))(g_progress_event_exe+0x1591a0))(&m.event_name,L"BrgActivateEscalator",0,0,1);
    BYTE named[0x50]={0};lid_memcpy(named+0x48,&m.event_name,8);
    if(!m.event_name||!progress_event_name_is(named,"BrgActivateEscalator"))return 0;
    m.game_class=*(void**)((BYTE*)game+0x50);m.ui_class=*(void**)((BYTE*)ui+0x50);
    m.chunk_class=*(void**)((BYTE*)c+0x50);m.random_class=*(void**)((BYTE*)r+0x50);m.pawn_class=*(void**)((BYTE*)p+0x50);
    m.game_chunk=gc;m.game_random=gr;m.ui_pawn=up;*out=m;return 1;
}
static int lid_travel_depart_native(void*game,void*ui,void*stage,void*volume,unsigned destination){
    LidTravelDeparture*m=&g_travel_departure_meta;void*current=0,*chunk,*random,*pawn;
    if(!lid_travel_ready()||!r15_same_context(&g_travel_menu_context,&g_checks_delivery.queue.context)||
       __atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE)!=g_travel_entry_serial||
       !lid_travel_allowed(g_checks_delivery.travel.goal,__atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),destination)||
       !lid_travel_gate(g_travel_input,game,ui,stage,&current)||current!=volume)return 0;
    chunk=lid_travel_object(game,m->game_chunk);random=lid_travel_object(game,m->game_random);pawn=lid_travel_object(ui,m->ui_pawn);
    if(!m->activate||*(void**)((BYTE*)game+0x50)!=m->game_class||*(void**)((BYTE*)ui+0x50)!=m->ui_class||
       !chunk||!random||!pawn||!readable_range(chunk,0x58)||!readable_range(random,0x58)||!readable_range(pawn,0x58)||
       *(void**)((BYTE*)chunk+0x50)!=m->chunk_class||*(void**)((BYTE*)random+0x50)!=m->random_class||*(void**)((BYTE*)pawn+0x50)!=m->pawn_class){
        if(!lid_travel_departure_prepare(m,game,ui)){lid_travel_trace(0,12,0);return 0;}
        chunk=lid_travel_object(game,m->game_chunk);random=lid_travel_object(game,m->game_random);pawn=lid_travel_object(ui,m->ui_pawn);
    }
    void*point=lid_travel_object(volume,g_travel_gate_meta.target);
    if(!point||!lid_floor_is_a(point,"Actor",&g_progress_event_ops))return 0;
    BYTE parameters[256]={0};
    if(!lid_travel_event(chunk,&m->chunk,parameters)||!(*(unsigned*)(parameters+m->chunk.offset[0])&1)){
        lid_travel_trace(0,13,0);return 0;
    }
    if(!lid_travel_permit_publish(&g_travel_permit,&g_checks_delivery.queue.context,g_travel_entry_serial,
        g_checks_delivery.travel.goal,__atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE),destination))return 0;
    lid_memset(parameters,0,sizeof(parameters));lid_memcpy(parameters+m->offset[0],&m->event_name,8);
    lid_memcpy(parameters+m->offset[2],&point,8);
    LidFloorLayout action={0};action.function=m->activate;action.size=m->size;
    if(!lid_travel_event(game,&action,parameters)||!(*(unsigned*)(parameters+m->offset[4])&m->return_mask)){
        (void)lid_travel_permit_clear(&g_travel_permit);lid_travel_trace(0,14,0);return 0;
    }
    /* Same ordered continuation as the native UI case16/17. */
    (void)lid_travel_event(random,&m->save,0);(void)lid_travel_event(random,&m->capture,0);
    (void)lid_travel_event(random,&m->colors,0);(void)lid_travel_event(pawn,&m->reset,0);
    g_travel_departure=1;g_travel_departure_deadline=g_checks_delivery.disk.ops.clock()+15000;
    log_ascii("AP TENGOKU TRAVEL R376: selected destination passed to native escalator activation; awaiting native request/arrival.");
    return 1;
}
#endif
