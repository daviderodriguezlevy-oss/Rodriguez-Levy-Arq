import cv2,numpy as np,glob,sys
O='/home/claude/sitio/img_orig/'
def stats(img):
    l=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32).reshape(-1,3);return l.mean(0),l.std(0)
def ref(names):
    S=[stats(cv2.imread(O+n+'.jpg')) for n in names];return np.mean([s[0] for s in S],0),np.mean([s[1] for s in S],0)
def transfer(img,src,dst,k):
    (ms,ss),(md,sd)=src,dst
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB).astype(np.float32)
    out=(lab-ms)*(sd/ss)+md
    out=lab*(1-k)+out*k
    return cv2.cvtColor(np.clip(out,0,255).astype(np.uint8),cv2.COLOR_LAB2BGR)
INT=['zs06','zs01','zs03','zs05','zs10','zs11','zp01','zp02','zp03','hp_01','hp_02','hs1_01','hs2_01','of2_01']
EXT=['fachada','exterior_aerea','exterior_balcon']
U='/mnt/user-data/uploads/'
NEW=[('b8d2757c','zs12',INT),('d1c775d7','zs13',INT),('4f7bd3da','exterior_trasera',EXT),('9161562e','zs14',INT),('4b7a444d','zs15',INT),('8d949584','zs16',INT)]
if __name__=="__main__":
  ri,re_=ref(INT),ref(EXT)
  for u,n,R in NEW:
      img=cv2.imread(U+u+'-image.png');img=cv2.resize(img,(1672,941),interpolation=cv2.INTER_AREA)
      out=transfer(img,stats(img),ri if R is INT else re_,0.7)
      cv2.imwrite(O+n+'.jpg',out,[cv2.IMWRITE_JPEG_QUALITY,88])
      cv2.imwrite(O+n+'_t.jpg',cv2.resize(out,(720,405),interpolation=cv2.INTER_AREA),[cv2.IMWRITE_JPEG_QUALITY,85])
      print(n,stats(img)[0].round(1),stats(out)[0].round(1),(ri if R is INT else re_)[0].round(1))
