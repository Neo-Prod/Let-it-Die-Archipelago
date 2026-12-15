#ifndef LID_FLOOR_ENTRY_RUNTIME_R391_H
#define LID_FLOOR_ENTRY_RUNTIME_R391_H
#include "floor_entry_limit.h"
/* Shared native constant getter: original once, two exact keys, no DB/bag writes,
   allocations, file reads, reflection or recurring work on the query path. */
typedef int(WINAPI*LidFloorConstInt)(void*,const RawFString*,int*);
static LidFloorConstInt g_floor_entry_original;
static unsigned g_floor_entry_install_state;
static int WINAPI lid_floor_entry_get_const(void*self,const RawFString*id,int*out){
    LidFloorConstInt original=__atomic_load_n(&g_floor_entry_original,__ATOMIC_ACQUIRE);
    int result=original?original(self,id,out):0;
    if(!g_win.GetLastError||!g_floor_error_set)return result;
    DWORD error=g_win.GetLastError();LidFloorTarget effective;const LidFloorTarget*policy=0;
    DWORD owner=__atomic_load_n(&g_floor_owner,__ATOMIC_ACQUIRE);
    if(!result||!owner||!g_ap_mode_active||!g_progress_runtime_mutex.ops.thread_id||
       g_progress_runtime_mutex.ops.thread_id()!=owner||!g_progress_host.peer.bound||
       !g_progress_host.peer.granted||g_progress_host.poisoned)goto done;
    if(g_floor_pair.have_current&&lid_floor_session(&g_floor_pair.current,&g_progress_host.peer.binding))policy=&g_floor_pair.current;
    else if(g_floor_pair.have_pending&&lid_floor_session(&g_floor_pair.pending,&g_progress_host.peer.binding)){
        effective=g_floor_pair.pending;effective.received=0;policy=&effective;
    }
    if(!lid_floor_entry_active(policy)||!readable_range(id,sizeof(*id))||
       (id->num!=20&&id->num!=24)||id->max<id->num||id->max>65536||
       !readable_range(id->data,(size_t)id->num*2)||
       !lid_floor_entry_key((const unsigned short*)id->data,(unsigned)id->num)||
       !progress_native_writable(out,sizeof(*out)))goto done;
    *out=(int)lid_floor_entry_capacity(policy);
done:g_floor_error_set(error);return result;
}
static int floor_entry_native_prepare(void*context){
    (void)context;BYTE*exe=g_progress_event_exe;
    static const BYTE prefix[15]={0x48,0x89,0x5c,0x24,0x10,0x48,0x89,0x74,0x24,0x18,0x57,0x48,0x83,0xec,0x20};
    if(g_floor_entry_install_state)return g_floor_entry_install_state==1;
    if(!exe||!g_ap_mode_active||!g_floor_error_set||!g_win.GetLastError||
       !g_progress_runtime_mutex.ops.thread_id||g_progress_host.poisoned||
       !g_progress_host.peer.granted||!g_progress_host.grant_published||
       g_progress_runtime_mutex.ops.thread_id()!=__atomic_load_n(&g_floor_owner,__ATOMIC_ACQUIRE))return 0;
    g_floor_entry_install_state=2;void*previous=0;
    if(!readable_range(exe+0x2080438,8)||*(void**)(exe+0x2080438)!=exe+0xfd4450||
       !readable_range(exe+0xfd4450,sizeof(prefix))||!executable_ptr(exe,exe+0xfd4450)||
       !lid_wire_equal(exe+0xfd4450,prefix,sizeof(prefix))){
        log_ascii("AP FLOOR ENTRY R391: constant hook refused; entry-limit target retained pending.");return 0;
    }
    /* Publish the real original before the aligned virtual slot is replaced.
       No executable instruction or trampoline is changed for this feature. */
    __atomic_store_n(&g_floor_entry_original,(LidFloorConstInt)(exe+0xfd4450),__ATOMIC_RELEASE);
    if(!v076_write_vtable_slot((void**)(exe+0x2080438),(void*)lid_floor_entry_get_const,&previous)||previous!=exe+0xfd4450){
        log_ascii("AP FLOOR ENTRY R391: virtual slot installation refused; target retained pending.");return 0;
    }
    g_floor_entry_install_state=1;
    log_ascii("AP FLOOR ENTRY R391: native door allowance hook installed; bag and upper escalators unchanged.");return 1;
}
#endif
