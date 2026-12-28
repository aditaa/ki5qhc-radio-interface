// SPDX-License-Identifier: GPL-3.0-or-later
#include<bits/stdc++.h>
using namespace std;
const int K=8,W=90*K,H=73*K,S=W*H;
int obs[3*S],distt[2*S],prevv[2*S];
int X(int p){return p%W;} int Y(int p){return p%S/W;}
int id(double x,double y){return round(x*K)+W*round(y*K);}
void add(int p,int n){if(!obs[p])obs[p]=n;else if(obs[p]!=n)obs[p]=-1;}
void box(double x,double y,double w,double h,int l,int n,bool pad){
for(int j=max(0,int((y-h/2-1)*K));j<min(H,int((y+h/2+1)*K)+1);j++)
for(int i=max(0,int((x-w/2-1)*K));i<min(W,int((x+w/2+1)*K)+1);i++){
double d=hypot(max(0.,abs(x-i/8.)-w/2),max(0.,abs(y-j/8.)-h/2));
int p=i+j*W;
if(d<.30)for(int a=0;a<2;a++)if(l==a||l==2)add(p+a*S,n);
if(d<.56)add(p+2*S,pad?-1:n);
}}
map<int,vector<pair<int,int>>> pts;
int main(){
int n,l;double x,y,w,h;
while(cin>>n>>x>>y>>w>>h>>l){box(x,y,w,h,l,n,true);if(n>0)pts[n].push_back({id(x,y),l});}
for(auto &[net,v]:pts){
vector<int> starts;
auto push=[&](pair<int,int> p){starts.push_back(p.first);if(p.second==2)starts.push_back(p.first+S);};
push(v.front());v.erase(v.begin());
while(v.size()){
int best=INT_MAX,t=0;
for(int i=0;i<v.size();i++)for(int a:starts){
int b=v[i].first,d=abs(X(a)-X(b))+abs(Y(a)-Y(b));if(d<best)best=d,t=i;}
auto target=v[t];v.erase(v.begin()+t);
int b=target.first;
fill(distt,distt+2*S,INT_MAX);
priority_queue<pair<int,int>>q;
auto visit=[&](int a,int p,int d){
if(d>=distt[p]||(obs[p]&&obs[p]!=net))return;
int dx=abs(X(b)-X(p)),dy=abs(Y(b)-Y(p));
distt[p]=d;prevv[p]=a;q.push({-d-10*max(dx,dy)-4*min(dx,dy),p});};
for(int a:starts)visit(-1,a,0);
int end=-1;
while(!q.empty()){
int p=q.top().second;q.pop();
if(p==b||(target.second==2&&p==b+S)){end=p;break;}
int a=prevv[p];
for(int k:{1,-1,W,-W,W+1,W-1,-W+1,-W-1}){
int z=p+k;if(X(z)<6||Y(z)<6||X(z)>W-6||Y(z)>H-6)continue;
visit(p,z,distt[p]+(abs(k)==1||abs(k)==W?10:14)+(a!=-1&&p-a!=k?24:0)+(p>=S?1:0));}
if(!obs[p%S+2*S])visit(p,p>=S?p-S:p+S,distt[p]+380);
}
if(end<0){cerr<<"fail "<<net<<" "<<X(b)/8.<<" "<<Y(b)/8.<<endl;return 2;}
push(target);
int e=end;
for(int p=end;prevv[p]!=-1;p=prevv[p]){
int a=prevv[p];starts.push_back(p);
box(X(p)/8.,Y(p)/8.,.18,.18,p/S,net,false);
if(abs(p-a)==S){box(X(p)/8.,Y(p)/8.,.65,.65,2,net,true);cout<<net<<" V "<<X(p)/8.<<" "<<Y(p)/8.<<endl;e=a;}
else if(prevv[a]==-1||a-prevv[a]!=p-a){cout<<net<<" "<<(p/S)<<" "<<X(e)/8.<<" "<<Y(e)/8.<<" "<<X(a)/8.<<" "<<Y(a)/8.<<endl;e=a;}
}
}
}
}

