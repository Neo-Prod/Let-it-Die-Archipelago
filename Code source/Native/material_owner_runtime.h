#ifndef LID_MATERIAL_OWNER_RUNTIME_R104_H
#define LID_MATERIAL_OWNER_RUNTIME_R104_H
#if LID_MATERIAL_CAPABILITY_ENABLED && LID_CHECKS_DELIVERY_ENABLED && LID_CHECKS_DIAGNOSTIC_ENABLED
#include "material_owner_snapshot.h"
static R104Cache g_material_owner_cache;
static uint64_t checks_material_current_game(void*unused){
 (void)unused;return (uint64_t)(ULONG_PTR)progress_native_game(g_checks_diag.exe);
}
/* Same current-session proofs as the chest stamp; only material map policy
   includes the exact HZM/51 catalogue. Chest notifications stay first40-only. */
static int checks_material_stamp(void*unused,R74Stamp*out){
    (void)unused;R74Stamp s={0};char map[3][64]={{0}};unsigned owner=g_checks_diag.owner;
    if(!out||!owner||!g_get_tid||g_get_tid()!=owner||!checks_session()||
       !__atomic_load_n(&g_checks_diag.armed,__ATOMIC_ACQUIRE)||
       __atomic_load_n(&g_checks_delivery.state,__ATOMIC_ACQUIRE)!=R26_ACTIVE||
       __atomic_load_n(&g_checks_delivery.stop,__ATOMIC_ACQUIRE)||
       !checks_delivery_rotation_ready(owner)||!r25_host_context(&g_progress_host,&s.context)||
       !r15_same_context(&s.context,&g_checks_delivery.queue.context))return 0;
    s.epoch=__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE);s.revision=r35_revision(&g_checks_rotation_proof);
    checks_map(map);
    for(unsigned i=0;i<16;i++){s.floor[i]=map[1][i];if(!s.floor[i])break;}
    for(unsigned i=0;i<32;i++){s.area[i]=map[2][i];if(!s.area[i])break;}
    if(!s.epoch||!r15_ascii(s.floor,16)||!r15_ascii(s.area,32)||!r22_map_floor(s.floor,s.area))return 0;
    int known=s.floor[0]=='H'&&r351_map_floor(s.floor,s.area)!=0;
    for(unsigned i=0;!known&&i<101;i++){
        size_t nf=lid_strlen(r33_nodes[i].floor),na=lid_strlen(r33_nodes[i].area);
        if(nf<16&&na<32&&!lid_memcmp(s.floor,r33_nodes[i].floor,nf+1)&&!lid_memcmp(s.area,r33_nodes[i].area,na+1)){known=1;break;}
    }
    if(!known||s.epoch!=__atomic_load_n(&g_hub_entry_signal.serial,__ATOMIC_ACQUIRE)||
       s.revision!=r35_revision(&g_checks_rotation_proof)||!checks_delivery_rotation_ready(owner))return 0;
    *out=s;return 1;
}
/* Existing stamp proves active session/queue/rotation/map/epoch on owner.
   The snapshot itself does not prove module SHA, hook ownership or writability.
   No automatic call site until pickup hook preconditions are bound. */
static int checks_material_owner_snapshot(uint64_t expected_player,uint64_t expected_manager,R104Snapshot*out){
 R104Ops ops={g_checks_ops,0,g_checks_diag.owner,(uint64_t)(ULONG_PTR)g_checks_diag.exe,
             checks_chest_thread,checks_material_stamp,checks_material_current_game,checks_chest_scope_begin,checks_chest_scope_end};
 /* Snapshot path is read-only: cache VM region queries for this synchronous
    walk only. UObject/FName values are always read again, never cached. */
 int scope=checks_chest_scope_begin(0);
 int ok=r104_snapshot(&g_material_owner_cache,&ops,expected_player,expected_manager,out);
 checks_chest_scope_end(0,scope);return ok;
}
#endif
#endif
