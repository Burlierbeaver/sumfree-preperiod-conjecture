/* SPDX-License-Identifier: MIT
   Part of the verification code for J. Laclair, "On the Period and Preperiod Conjectures for
   Greedy 2-Sumfree Sequences" (2026), concerning arXiv:2609.18522v1 (van Berkel and Bosma).

   Greedy strict 2-sumfree sequence S_{f,g}: s0=f, s1=g, then each next term is the least
   integer > previous that is not a sum of two DISTINCT earlier terms.
   Computes terms up to value LIMIT using a bitset of 2-sums (exact).
   Output: k p m  (preperiod length, period length in terms, period modulus m = s_{i+p}-s_i)
   determined from the computed segment, plus a Theorem-15-style certificate flag. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64;
static inline int getb(const u64*b, long i){return (b[i>>6]>>(i&63))&1;}
static inline void setb(u64*b, long i){b[i>>6]|=1ULL<<(i&63);}
int main(int argc,char**argv){
  long f=atol(argv[1]), g=atol(argv[2]); long LIMIT=atol(argv[3]); int dump = argc>4 ? atoi(argv[4]) : 0;
  long W=(LIMIT>>6)+2;
  u64 *inS=calloc(W+1,8), *sum=calloc(2*W+4,8);
  long cap=1<<20, n=0; long *s=malloc(cap*sizeof(long));
  /* add element x: mark x+a for all a in S with a<x, i.e. OR (inS bits [0,x)) shifted by x */
  #define ADD(x) do{ long _x=(x); if(n==cap){cap*=2;s=realloc(s,cap*sizeof(long));} s[n++]=_x; \
     long ws=_x>>6, sh=_x&63; long top=(_x>>6); \
     for(long w=0; w<=top; w++){ u64 v=inS[w]; if(w==top){ u64 mask = (_x&63)? ((1ULL<<(_x&63))-1):0; v&=mask;} if(!v) continue; \
        long t=w+ws; if(t<2*W+2){ sum[t]|=v<<sh; if(sh && t+1<2*W+2) sum[t+1]|=v>>(64-sh);} } \
     setb(inS,_x); }while(0)
  ADD(f); ADD(g);
  for(long x=g+1; x<LIMIT; x++){ if(!getb(sum,x)) ADD(x); }
  if(dump){ for(long i=0;i<n && i<dump;i++) printf("%ld ", s[i]); printf("\n"); }
  /* find minimal period p (in terms) and minimal preperiod k such that s[i+p]-s[i] = m for all k<=i<n-p,
     requiring the periodic stretch to cover at least the last 60% of terms and >= 6 periods */
  long bestp=-1,bestk=-1,bestm=-1;
  for(long p=1;p<=n/8 && p<=200000;p++){
    long m=s[n-1]-s[n-1-p]; long i=n-1-p;
    while(i>=0 && s[i+p]-s[i]==m) i--;
    long k=i+1; long stretch=n-k;
    if(stretch>=6*p && k<=0.4*n){ bestp=p; bestk=k; bestm=m; break; }
  }
  /* certificate (Theorem 15 of van Berkel-Bosma): choose M a multiple of m with M>=s[k] (preperiod
     contained in block 0); require that the characteristic sequence on [M,5M) is 4 identical nonzero blocks */
  int cert=0; long M=-1;
  if(bestp>0){ M=((s[bestk]+bestm-1)/bestm)*bestm; if(M<bestm)M=bestm;
    if(5*M<LIMIT){ cert=1; for(long i=M;i<4*M && cert;i++) if(getb(inS,i)!=getb(inS,i+M)) cert=0;
      int nz=0; for(long i=M;i<2*M;i++) if(getb(inS,i)){nz=1;break;} if(!nz) cert=0; } }
  printf("%ld %ld %ld %ld %ld %d %ld\n", f, g, bestk, bestp, bestm, cert, n);
  return 0;
}
