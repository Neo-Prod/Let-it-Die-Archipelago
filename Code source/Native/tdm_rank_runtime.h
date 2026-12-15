#ifndef LID_TDM_RANK_RUNTIME_H
#define LID_TDM_RANK_RUNTIME_H
#include "tdm_rank_policy.h"
#include "tdm_rank_patch.h"
/* TDM-only row-copy, score lookup and four UI getters. The original routines
   run on their normal callers. No repository scan, IO or thread per getter. */
typedef void*(WINAPI*LidTdmCopy)(void*,const void*,uintptr_t,uintptr_t);
typedef void*(WINAPI*LidTdmScore)(void*,void*,int);
typedef int(WINAPI*LidTdmUiNumber)(void*,int,void*);
typedef int(WINAPI*LidTdmUiId)(void*,void*,void*);
typedef int(WINAPI*LidTdmUiList)(void*,void*);
static LidPSPatchSet g_tdm_patches;
static LidTdmCopy g_tdm_copy_original;
static LidTdmScore g_tdm_score_original,g_tdm_index_original;
static LidTdmUiNumber g_tdm_ui_score_original,g_tdm_ui_index_original;
static LidTdmUiId g_tdm_ui_id_original;
static LidTdmUiList g_tdm_ui_list_original;
static BYTE*g_tdm_image;
static void(WINAPI*g_tdm_error_set)(DWORD);
static int lid_tdm_active(void){return g_tdm_thresholds_schema==1&&g_ap_mode_active&&g_savedata_route_active&&
    g_v074_cfg.valid&&__atomic_load_n(&g_tdm_patches.state,__ATOMIC_ACQUIRE)==LID_PSP_ACTIVE;}
static int lid_tdm_id(const RawFString*id,int rank){
    if(rank<0||rank>=15||!id||id->num!=15||id->max<15||id->max>256||
       !id->data||!readable_range(id->data,30))return 0;
    const wchar_t*prefix=L"TDM_RANK_";wchar_t expected[15];
    for(unsigned j=0;j<9;j++)expected[j]=prefix[j];
    expected[9]=L'0';expected[10]=(wchar_t)(L'1'+rank/3);expected[11]=L'_';
    expected[12]=L'0';expected[13]=(wchar_t)(L'1'+rank%3);expected[14]=0;
    return lid_memcmp(id->data,expected,30)==0;
}
static void lid_tdm_record(void*out,const void*source){
    uintptr_t at=(uintptr_t)source,dest=(uintptr_t)out;RawFString id;
    long long index,min,max;
    if(!at||at<8||!dest||(at<=dest?dest-at<0xd0:at-dest<0xd0)||
       !readable_range((void*)(at-8),0xd9)||!progress_native_writable(out,0xd0)||
       *(void**)(at-8)!=(void*)(g_tdm_image+0x20cb638)||*((BYTE*)source+0xd0)!=1)return;
    lid_memcpy(&index,(BYTE*)out+0x10,8);lid_memcpy(&min,(BYTE*)out+0x38,8);lid_memcpy(&max,(BYTE*)out+0x40,8);
    lid_memcpy(&id,out,sizeof(id));
    if(index<0||index>=15||!lid_tdm_id(&id,(int)index)||!lid_tdm_row_scale((int)index,min,max))return;
    min=lid_tdm_min[index];max=index==14?10000:lid_tdm_min[index+1];
    if(lid_memcmp((BYTE*)out+0x38,&min,8))lid_memcpy((BYTE*)out+0x38,&min,8);
    if(lid_memcmp((BYTE*)out+0x40,&max,8))lid_memcpy((BYTE*)out+0x40,&max,8);
}
static void*WINAPI lid_tdm_copy(void*out,const void*source,uintptr_t a,uintptr_t b){
    void*result=g_tdm_copy_original(out,source,a,b);DWORD error=g_win.GetLastError();
    if(lid_tdm_active()&&result==out)lid_tdm_record(out,source);
    g_tdm_error_set(error);return result;
}
static void*WINAPI lid_tdm_score(void*self,void*out,int point){
    int index=lid_tdm_rank_index(point);
    if(lid_tdm_active()&&self==(void*)(g_tdm_image+0x27aa7cc)&&index>=0)
        return g_tdm_index_original(self,out,index);
    return g_tdm_score_original(self,out,point);
}
static void lid_tdm_ui_rows(void*self){
    void*data;RawArray list;
    if(!lid_tdm_active()||!self||!readable_range(self,0x70)||
       *(void**)self!=(void*)(g_tdm_image+0x207fae0))return;
    lid_memcpy(&data,(BYTE*)self+0x68,sizeof(data));
    if(!data||!readable_range((BYTE*)data+0x5dc,sizeof(list)))return;
    lid_memcpy(&list,(BYTE*)data+0x5dc,sizeof(list));
    if(list.num!=15||list.max<15||list.max>65536||!list.data||
       !readable_range(list.data,15*0x48)||!progress_native_writable(list.data,15*0x48))return;
    /* All rows must be known before any write. Native getters execute this on
       their ordinary game/UI thread, including a cache loaded before AP. */
    for(int i=0;i<15;i++){
        BYTE*r=(BYTE*)list.data+(size_t)i*0x48;RawFString id;int min,max;
        lid_memcpy(&id,r,sizeof(id));lid_memcpy(&min,r+0x20,4);lid_memcpy(&max,r+0x24,4);
        if(!lid_tdm_id(&id,i)||!lid_tdm_row_scale(i,min,max))return;
    }
    for(int i=0;i<15;i++){
        BYTE*r=(BYTE*)list.data+(size_t)i*0x48;int min=lid_tdm_min[i],max=i==14?10000:lid_tdm_min[i+1];
        if(lid_memcmp(r+0x20,&min,4))lid_memcpy(r+0x20,&min,4);
        if(lid_memcmp(r+0x24,&max,4))lid_memcpy(r+0x24,&max,4);
    }
}
static int WINAPI lid_tdm_ui_score(void*self,int point,void*out){
    DWORD error=g_win.GetLastError();lid_tdm_ui_rows(self);g_tdm_error_set(error);
    return g_tdm_ui_score_original(self,point,out);
}
static int WINAPI lid_tdm_ui_id(void*self,void*id,void*out){
    DWORD error=g_win.GetLastError();lid_tdm_ui_rows(self);g_tdm_error_set(error);
    return g_tdm_ui_id_original(self,id,out);
}
static int WINAPI lid_tdm_ui_index(void*self,int index,void*out){
    DWORD error=g_win.GetLastError();lid_tdm_ui_rows(self);g_tdm_error_set(error);
    return g_tdm_ui_index_original(self,index,out);
}
static int WINAPI lid_tdm_ui_list(void*self,void*out){
    DWORD error=g_win.GetLastError();lid_tdm_ui_rows(self);g_tdm_error_set(error);
    return g_tdm_ui_list_original(self,out);
}
static void tdm_prepare_at_idle(void){
    if(g_tdm_thresholds_schema!=1||g_tdm_patches.state)return;
#if LID_NATIVE_RELOAD_ENABLED
    if(!g_reload_runtime.proxy_verified||!g_reload_runtime.exe||!progress_reload_idle_valid()||
       !g_get_tid||g_get_tid()!=g_reload_runtime.writer)return;
    g_tdm_image=g_reload_runtime.exe;
    void*kernel=lid_find_module_ascii("kernel32.dll");
    if(!kernel||!g_win.GetLastError||!readable_range(g_tdm_image+0x27aa7cc,8)||
       *(void**)(g_tdm_image+0x27aa7cc)!=(void*)(g_tdm_image+0x211f730))goto refused;
    g_tdm_error_set=(void*)lid_get_export(kernel,"SetLastError");
    if(!g_tdm_error_set||!executable_ptr(g_tdm_image,g_tdm_image+0x126dc60))goto refused;
    R32CallPatchOps ops={{&g_reload_runtime,progress_reload_patch_quiet,progress_reload_patch_read,progress_reload_patch_alloc,
        progress_reload_patch_free,progress_reload_patch_write,progress_reload_patch_protect,progress_reload_patch_flush},{0}};
    void*detours[]={lid_tdm_copy,lid_tdm_score,lid_tdm_ui_score,lid_tdm_ui_id,lid_tdm_ui_index,lid_tdm_ui_list};
    if(!lid_psp_prepare(&g_tdm_patches,(uintptr_t)g_tdm_image,1,lid_tdm_profiles,detours,6,&ops))goto refused;
#define LID_TDM_ORIGINAL(name,index) name=(__typeof__(name))g_tdm_patches.entries[index].original
    LID_TDM_ORIGINAL(g_tdm_copy_original,0);LID_TDM_ORIGINAL(g_tdm_score_original,1);
    LID_TDM_ORIGINAL(g_tdm_ui_score_original,2);LID_TDM_ORIGINAL(g_tdm_ui_id_original,3);
    LID_TDM_ORIGINAL(g_tdm_ui_index_original,4);LID_TDM_ORIGINAL(g_tdm_ui_list_original,5);
#undef LID_TDM_ORIGINAL
    g_tdm_index_original=(LidTdmScore)(g_tdm_image+0x126dc60);
    if(!lid_psp_publish(&g_tdm_patches,&ops))goto refused;
    log_ascii("LID_TDM_THRESHOLDS_v1");return;
refused:
    if(!g_tdm_patches.state)g_tdm_patches.state=LID_PSP_FAILED;
    log_ascii("AP TDM R384: rank policy refused; unrelated AP features retained.");
#endif
}
#endif
