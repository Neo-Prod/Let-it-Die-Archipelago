#ifndef LID_TENGOKU_TRAVEL_HANDOFF_R368_H
#define LID_TENGOKU_TRAVEL_HANDOFF_R368_H
/* Copied plugin data only. Neither endpoint waits or borrows a UObject.
   A permit is session/entry-bound and can be consumed only once. */
typedef struct LidTravelPermit {
    unsigned lock,armed,destination,serial;R15Context context;
} LidTravelPermit;
static int lid_travel_permit_lock(LidTravelPermit*p){
    unsigned zero=0;return p&&__atomic_compare_exchange_n(&p->lock,&zero,1,0,__ATOMIC_ACQUIRE,__ATOMIC_RELAXED);
}
static int lid_travel_permit_clear(LidTravelPermit*p){
    if(!lid_travel_permit_lock(p))return 0;p->armed=0;__atomic_store_n(&p->lock,0,__ATOMIC_RELEASE);return 1;
}
static int lid_travel_permit_publish(LidTravelPermit*p,const R15Context*c,unsigned serial,unsigned goal,uint64_t unlocked,unsigned destination){
    if(!c||!r15_context_valid(c)||!serial||!lid_travel_allowed(goal,unlocked,destination)||!lid_travel_permit_lock(p))return 0;
    p->context=*c;p->serial=serial;p->destination=destination;p->armed=1;
    __atomic_store_n(&p->lock,0,__ATOMIC_RELEASE);return 1;
}
static int lid_travel_permit_take(LidTravelPermit*p,const R15Context*c,unsigned serial,unsigned goal,uint64_t unlocked,unsigned*out){
    if(!out||!c||!lid_travel_permit_lock(p))return 0;
    int ok=p->armed&&p->serial==serial&&r15_same_context(&p->context,c)&&lid_travel_allowed(goal,unlocked,p->destination);
    if(ok){*out=p->destination;p->armed=0;}
    __atomic_store_n(&p->lock,0,__ATOMIC_RELEASE);return ok;
}
#endif
