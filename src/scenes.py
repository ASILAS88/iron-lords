# Картины рассказа tale/ИМЯ.webp (3:4): листы art/tale1.jpg и art/tale2.jpg (2 на 2) и art/execution.jpg. Имена как в SC и news() в index.html. python3 scenes.py
import os
from PIL import Image,ImageFilter
D=os.path.dirname(os.path.abspath(__file__))+'/';os.makedirs(D+'../tale',exist_ok=True)
def put(im,n):
    w,h=im.size;k=min(w/3,h/4);a,b=3*k,4*k;im.crop((int((w-a)/2),int((h-b)/2),int((w+a)/2),int((h+b)/2))).resize((600,800),Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.2,60,2)).save(f'{D}../tale/{n}.webp',quality=78,method=6)
for f,N in(('tale1',('metal','guard','king','oath')),('tale2',('refuse','taken','won','lost'))):
    s=Image.open(f'{D}art/{f}.jpg').convert('RGB');W,H=s.size;w,h=W/2,H/2;m=.012*W                 # m: тёмная полоса между клетками
    for i,n in enumerate(N):x,y=i%2,i//2;put(s.crop((int(x*w+m),int(y*h+m),int((x+1)*w-m),int((y+1)*h-m))),n)
put(Image.open(D+'art/execution.jpg').convert('RGB'),'doom')
