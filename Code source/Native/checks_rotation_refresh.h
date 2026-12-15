#ifndef LID_CHECKS_ROTATION_REFRESH_R387_H
#define LID_CHECKS_ROTATION_REFRESH_R387_H
#include <stdint.h>
/* A completed native Core return may rebuild Stage without a hub-area event.
   Foreign thread publishes only an atomic revision. All other fields belong
   to the existing game-thread owner. No queue, item/save work or engine calls. */
typedef struct R387Refresh {
    uint64_t requested,handled,active,started,last;
    unsigned scheduled;
} R387Refresh;
static int r387_notify(R387Refresh*s,unsigned result,uint64_t revision){
    if(!s||result!=1||!revision)return 0;
    uint64_t old=__atomic_load_n(&s->requested,__ATOMIC_ACQUIRE);
    for(unsigned i=0;i<32;i++){
        if(old>=revision)return 1;
        if(__atomic_compare_exchange_n(&s->requested,&old,revision,0,__ATOMIC_ACQ_REL,__ATOMIC_ACQUIRE))return 1;
    }
    return 0;
}
static int r387_pending(const R387Refresh*s){
    return s&&__atomic_load_n(&s->requested,__ATOMIC_ACQUIRE)>__atomic_load_n(&s->handled,__ATOMIC_ACQUIRE);
}
/* Owner only: 0 idle/rate limited, 1 preflight allowed, -1 timed out.
   A failed preflight waits at most60s, at most10 probes/s, never busy waits. */
static int r387_due(R387Refresh*s,uint64_t now){
    if(!r387_pending(s))return 0;
    uint64_t revision=__atomic_load_n(&s->requested,__ATOMIC_ACQUIRE);
    if(s->active!=revision){s->active=revision;s->started=now;s->scheduled=0;}
    if(now<s->started||now-s->started>=60000)return -1;
    if(s->scheduled&&now>=s->last&&now-s->last<100)return 0;
    s->last=now;s->scheduled=1;return 1;
}
static void r387_finish(R387Refresh*s){
    if(s&&s->active>__atomic_load_n(&s->handled,__ATOMIC_ACQUIRE))
        __atomic_store_n(&s->handled,s->active,__ATOMIC_RELEASE);
}
#endif
