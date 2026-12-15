#ifndef LID_TENGOKU_TRAVEL_PROGRESS_R377_H
#define LID_TENGOKU_TRAVEL_PROGRESS_R377_H
/* Owner-only notifications. No IO, native mutation, arena reward or retry loop. */
typedef void(WINAPI*LidTravelReturnExec)(void*,void*,void*,void*);
static Hook g_travel_return_hook;
static LidTravelReturnExec g_travel_return_original;
static struct {unsigned armed,serial,completed;R15Context context;} g_travel_return_proof;
static void lid_travel_unlock_observed(uint64_t bit,unsigned completed,const char*reason){
    if(!bit||!lid_travel_ready())return;
    uint64_t known=__atomic_load_n(&g_checks_delivery.travel.unlocked,__ATOMIC_ACQUIRE)|
        __atomic_load_n(&g_checks_delivery.travel.pending,__ATOMIC_ACQUIRE);
    if(known&bit)return;
    __atomic_fetch_or(&g_checks_delivery.travel.pending,bit,__ATOMIC_RELEASE);
    char line[192];size_t pos=0;line[0]=0;
    append_ascii(line,sizeof(line),&pos,"AP TENGOKU TRAVEL R377: proof=");append_ascii(line,sizeof(line),&pos,reason);
    append_ascii(line,sizeof(line),&pos," completed=");append_dec(line,sizeof(line),&pos,completed);
    append_ascii(line,sizeof(line),&pos," unlock pending=");append_dec(line,sizeof(line),&pos,completed+1);line[pos]=0;log_ascii(line);
}
static void lid_travel_area_observed(void*stage,int empty,int hub_return){
    if(!g_travel_installed||!g_get_tid||g_get_tid()!=g_checks_diag.owner)return;
    if(!lid_travel_ready()){g_travel_return_proof.armed=0;return;}
    void*game,*ui,*current;
    if(!lid_travel_roots(&game,&ui,&current)||current!=stage)return;
    if(!empty){
        unsigned floor=lid_travel_current(&g_travel_meta,stage);
        if(g_travel_return_proof.armed&&floor!=g_travel_return_proof.completed)g_travel_return_proof.armed=0;
        uint64_t bit=lid_travel_arrival_bit(g_checks_delivery.travel.goal,floor);
        if(bit)lid_travel_unlock_observed(bit,floor-1,"next_floor_arrived");return;
    }
    /* A real outside->hub setter event, not initial login or any empty field.
       Entry signal serial is still the old one until the observer publishes it. */
    if(hub_return&&g_travel_return_proof.armed&&
       g_travel_return_proof.serial==__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE)&&
       r15_same_context(&g_travel_return_proof.context,&g_checks_delivery.queue.context)){
        unsigned floor=g_travel_return_proof.completed;
        lid_travel_unlock_observed(lid_travel_return_bit(g_checks_delivery.travel.goal,floor,1),floor,"native_return_machine_arrived");
    }
    g_travel_return_proof.armed=0;
}
static void WINAPI lid_travel_return_exec(void*self,void*frame,void*result,void*extra){
    LidTravelReturnExec original=g_travel_return_original?g_travel_return_original:(LidTravelReturnExec)g_travel_return_hook.trampoline;
    if(!original)return;original(self,frame,result,extra);DWORD error=g_win.GetLastError();
    if(!g_travel_installed||g_travel_busy||!lid_travel_ready()||!readable_range(frame,0x3c)||!readable_range(result,16))goto end;
    void*caller=*(void**)((BYTE*)frame+0x1c);
    if(!lid_travel_node(frame,caller,"BrgSeqAct_Starthub","Update"))goto end;
    void*game,*ui,*stage;
    if(!lid_travel_roots(&game,&ui,&stage)||self!=game)goto end;
    g_travel_return_proof.armed=0;
    unsigned floor=lid_travel_current(&g_travel_meta,stage);
    if(!lid_travel_return_bit(g_checks_delivery.travel.goal,floor,1)||
       !lid_travel_string((const RawFString*)result,L"TRYPTAMINE_SERVER",32))goto end;
    g_travel_return_proof.serial=__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE);
    if(!g_travel_return_proof.serial)goto end;
    g_travel_return_proof.completed=floor;g_travel_return_proof.context=g_checks_delivery.queue.context;
    g_travel_return_proof.armed=1;
end:g_travel_error_set(error);
}
#endif
