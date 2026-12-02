#ifndef LID_TENGOKU_TRAVEL_DISK_R361_H
#define LID_TENGOKU_TRAVEL_DISK_R361_H
#include "tengoku_travel_core.h"
/* All IO belongs to the existing bridge worker. Owner only publishes bits.
   An unavailable/corrupt optional companion never faults checks/items. */
typedef struct LidTravelWorker {
    unsigned state,goal,enabled,error;uint64_t next,deadline,unlocked,pending,saved;
    wchar_t policy[1120],record[1120],temporary[1120];
} LidTravelWorker;
static int lid_travel_policy(unsigned*goal,unsigned*enabled,const BYTE*p,unsigned n,const R15Context*c){
    if(!goal||!enabled||!p||!c||n!=160||!lid_travel_equal(p,"LIDTRP01",8)||lid_travel_r32(p+8)!=1||lid_travel_r32(p+12)!=160||
       lid_travel_r32(p+16)!=c->pid||lid_travel_r32(p+20)!=c->client_pid||lid_travel_r64(p+24)!=c->birth||
       !lid_travel_equal(p+32,c->nonce,16)||!lid_travel_equal(p+48,c->run,32)||!lid_travel_equal(p+80,c->config,32)||
       !lid_travel_equal(p+112,c->writer,16)||!lid_travel_zero(p+136,20)||lid_travel_r32(p+156)!=lid_travel_hash(p,156))return 0;
    unsigned g=lid_travel_r32(p+128),on=lid_travel_r32(p+132);
    if(!lid_travel_goal(g)||on!=(unsigned)(g>=51))return 0;*goal=g;*enabled=on;return 1;
}
static int lid_travel_worker_init(LidTravelWorker*w,const wchar_t*dir){
    return w&&!w->state&&r26_path(w->policy,1120,dir,L"tengoku_travel_policy.bin")&&
        r26_path(w->record,1120,dir,L"tengoku_travel_state.bin")&&r26_path(w->temporary,1120,dir,L".tengoku-travel-state.tmp");
}
static int lid_travel_read(R26Ops*o,const wchar_t*path,BYTE*out,DWORD capacity,DWORD*size){
    HANDLE f=o->open(path,GENERIC_READ,FILE_SHARE_READ|FILE_SHARE_WRITE|4,0,OPEN_EXISTING,FILE_ATTRIBUTE_NORMAL,0);
    if(f==INVALID_HANDLE_VALUE){DWORD e=o->error();return e==2||e==3?0:-1;}
    int ok=o->read(f,out,capacity,size,0);int closed=o->close(f);return ok&&closed?1:-1;
}
static int lid_travel_save(LidTravelWorker*w,R26Ops*o,const R15Context*c,uint64_t value){
    BYTE raw[128];DWORD wrote=0;lid_travel_state_encode(raw,value,c->run,c->config);
    HANDLE f=o->open(w->temporary,GENERIC_WRITE,0,0,CREATE_ALWAYS,FILE_ATTRIBUTE_NORMAL,0);if(f==INVALID_HANDLE_VALUE)return 0;
    int ok=o->write(f,raw,128,&wrote,0)&&wrote==128;if(ok)ok=o->flush(f);int closed=o->close(f);
    if(ok&&closed&&o->replace(w->temporary,w->record,9)){w->saved=value;return 1;}
    (void)o->remove(w->temporary);return 0;
}
static void lid_travel_worker_poll(LidTravelWorker*w,R26Ops*o,const R15Context*c,uint64_t now){
    if(!w||!o||!c||now<w->next)return;w->next=now+500;
    unsigned state=__atomic_load_n(&w->state,__ATOMIC_ACQUIRE);
    if(state==2||state==3)return;
    if(!state){
        BYTE raw[161];DWORD got=0;unsigned goal=0,enabled=0;if(!w->deadline)w->deadline=now+60000;
        int read=lid_travel_read(o,w->policy,raw,161,&got);
        if(read!=1||!lid_travel_policy(&goal,&enabled,raw,got,c)){
            if(now>=w->deadline)__atomic_store_n(&w->state,2,__ATOMIC_RELEASE);return;
        }
        w->goal=goal;w->enabled=enabled;
        if(!enabled){__atomic_store_n(&w->state,2,__ATOMIC_RELEASE);return;}
        BYTE saved[129];got=0;uint64_t mask=0;read=lid_travel_read(o,w->record,saved,129,&got);
        if(read<0||(read==1&&!lid_travel_state_decode(&mask,saved,got,c->run,c->config))){
            w->error=1;__atomic_store_n(&w->state,3,__ATOMIC_RELEASE);return;
        }
        w->saved=mask;__atomic_store_n(&w->unlocked,mask,__ATOMIC_RELEASE);__atomic_store_n(&w->state,1,__ATOMIC_RELEASE);
    }
    uint64_t pending=__atomic_load_n(&w->pending,__ATOMIC_ACQUIRE)&LID_TRAVEL_MASK;
    uint64_t desired=w->saved|pending;
    if(desired!=w->saved){
        if(lid_travel_save(w,o,c,desired)){
            /* Publish only durable unlocks. A failed write stays pending with
               bounded worker retries and never changes other service state. */
            __atomic_store_n(&w->unlocked,desired,__ATOMIC_RELEASE);__atomic_fetch_and(&w->pending,~desired,__ATOMIC_ACQ_REL);w->error=0;
        }else w->error=2;
    }
}
static int lid_travel_worker_drained(const LidTravelWorker*w){return !w||!(__atomic_load_n(&w->pending,__ATOMIC_ACQUIRE)&~w->saved);}
#endif
