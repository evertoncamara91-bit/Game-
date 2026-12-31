# Segunda rodada (31/12/2026): opções D, E e F só para os sons em que o dono marcou "nenhum serve". p = plinkfx (CC0)
RT='l:BB_Retail Therapy Sample Pack/';WM='l:100-CC0-wood-metal-SFX/';BK='l:75-cc0-breaking-falling-hit-sfx/bfh1_';BG='l:25-CC0-bang-sfx/';AG='l:40-cc0-water-splash-slime-sfx/';RP='l:80-CC0-RPG-SFX/';CR='l:80-CC0-creature-SFX/';C2='l:80-CC0-creature-sfx-2/';S1='l:100-CC0-SFX/';S2='l:100-cc0-sfx-2/sfx100v2_';VE='l:Micro Pack - Organic Wooshes/';LP='l:30-cc0-sfx-loops/';PL='l:bb - Bottle Plops (Apr 2021)/Plop - ';ME='l:bb - Smol Mechanisms (May 2021)/'
def seq(ns,passo,t=1,v=1): return [f"{n}@{i*passo:.2f}*{t+(.03 if i%2 else -.03):.2f}~{v}" for i,n in enumerate(ns)]
def ps(g,n,passo=.42,t=1,v=1): return seq([f'p:{g}/{n}-{i}' for i in(1,2,3,4)],passo,t,v)
def casco(a,b,t):
    r=[]
    for i,q in enumerate([0,.13,.27,.62,.75,.89]): r+=[f"{a}@{q:.2f}*{t+(.05 if i%3==1 else 0):.2f}",f"{b}@{q+.01:.2f}*{t*.8:.2f}~.5"]
    return r
D2={
'toque':[['i:impactWood_light_003*1.3~.8'],['l:bb - Books Paper Writing (Jan 2021)/Hardcover Tap 1'],['p:mechanic/button-2']],
'painel':[['l:bb - Books Paper Writing (Jan 2021)/Page Turn Fast[0:.7]'],['r:bookFlip3'],[RT+'Flipping Pages 2[0:.6]']],
'acerto':[['p:hit/hit-light-2'],['r:chop*1.3'],['p:hit/stab-1']],
'afunda':[[WM+'wood_cracking_02*.6',AG+'loop_water_02@.4~.6[0:3]'],['p:hit/body-fall-2*.5','o:toilet_flush-2@.2*.55~.7[0:3]'],['r:creak2*.5',WM+'wood_breaking_02@.5*.7','o:bubbles-4@.9*.7']],
'assobio':[['p:shoot/ricochet-1*1.0'],['p:nature/bird-chirp-2*.6'],[VE+'Whistle 1',VE+'Whistle 3@.35*1.2']],
'balaagua':[['p:nature/dive-splash-1'],['p:nature/stone-drop-2'],[AG+'splash_10']],
'balde':[['p:farm/watering-can-1'],[S2+'loop_water_02[0:1.2]'],[AG+'splash_07','i:impactTin_medium_003~.35']],
'batida':[['p:hit/hit-heavy-1*.7',WM+'wood_breaking_01@.05'],['p:world/crate-break-2*.6'],['p:mechanic/door-heavy-1*.6',WM+'wood_cracking_03@.1']],
'bebe':[['o:drink-2[0:1.2]'],['o:drink-4[0:1.2]'],[PL+'Viscous 2[0:.5]',PL+'Viscous 3@.35[0:.5]',PL+'Viscous 4@.7[0:.5]']],
'bomba':[[ME+'Ratchet Harsh 1*.7[0:.6]',AG+'splash_03@.4~.6'],['p:mechanic/lever-1*.7','p:farm/watering-can-3@.25~.7'],['r:creak1*.9','o:water_flow-2@.3~.6[0:1]']],
'cabeca':[['p:hit/crit-1'],['p:hit/crit-3'],['i:impactGlass_medium_001*.8','p:hit/hit-heavy-2~.6']],
'canhao':[['p:explosion/explosion-big-1'],['p:explosion/explosion-2*.8',BG+'cannon_02'],[BG+'bang_10*.7','p:explosion/explosion-distant-2@.08~.7'],],
'casco':[['p:world/crate-break-1'],['p:world/crate-break-3*.8',BG+'bang_04~.4'],['p:hit/hit-heavy-3*.8',BK+'wood_falling_01@.06']],
'choque':[['p:hit/sword-clash-1'],['p:hit/sword-clash-3'],['l:Micro Pack - Kitchen Knives/Big Knife - Tap 1','i:impactPlate_light_001~.6']],
'colhe':[['p:farm/harvest-1'],['p:farm/harvest-3'],['p:nature/leaf-rustle-2[0:.8]']],
'embarca':[['p:footstep/step-wood-1*.8','p:footstep/step-wood-2@.35*.8'],[WM+'wood_hit_03','r:creak2@.12~.5'],['p:jump/land-2',WM+'wood_squeak_02@.1~.5']],
'espingarda':[['p:shoot/shotgun-1'],['p:shoot/shotgun-3'],[BG+'bang_06',BG+'shot_01@.01*.7']],
'forte':[['p:world/rock-crumble-1'],['p:world/rock-crumble-3*.8',BG+'bang_07~.5'],['p:explosion/debris-2']],
'galope':[casco('p:footstep/step-mud-1','p:hit/stomp-1',1),casco('p:footstep/step-gravel-2','p:world/thud-2',.85),casco('l:25-CC0-mud-sfx/mud_10','i:impactSoft_heavy_001',.9)],
'grilo':[['o:crickets-4*.85'],[S2+'loop_ambient_02'],['o:forest-2']],
'largada':[['r:cloth3*.7',WM+'wood_squeak_01@.3*.7'],[RT+'Course Fabric 2[0:.8]','r:creak3@.5*.6'],[AG+'splash_09~.7','r:creak1@.2*.7']],
'leme':[['p:mechanic/ratchet-1*.7'],['p:mechanic/lever-2*.8'],[WM+'wood_misc_03']],
'linha':[['p:farm/fishing-cast-1'],['p:farm/fishing-cast-3'],['p:world/toss-2',AG+'splash_01@.5~.4']],
'mar':[['p:nature/ocean-wave-1*.8'],[S2+'loop_water_01*.6'],[AG+'loop_water_01*.6']],
'panela':[['r:metalPot2'],['o:dishes-1[0:.8]'],[S1+'pot_01']],
'passo_areia':[ps('footstep','step-sand'),ps('footstep','step-gravel',.42,.85,.7),seq(['r:footstep05','r:footstep07','r:footstep08','r:footstep09'],.42,.8)],
'passo_grama':[ps('footstep','step-grass'),ps('footstep','step-mud',.42,1.1,.8),seq(['i:footstep_snow_000','i:footstep_snow_002','i:footstep_snow_003','i:footstep_snow_004'],.42,1.25)],
'peixe':[['p:farm/fish-bite-1'],['p:farm/fish-bite-3'],[AG+'splash_14','p:hit/slap-2@.2~.5']],
'pronto':[['o:ding-4'],['i:impactTin_medium_004','i:impactTin_medium_004@.2*1.1'],['l:Micro Pack - Kitchen Knives/Big Knife - Tap 2','l:Micro Pack - Kitchen Knives/Big Knife - Tap 2@.18*1.1']],
'raso':[['p:footstep/step-gravel-3*.5','p:footstep/step-gravel-1@.15*.5'],['p:jump/slide-2*.5'],[BK+'rock_falling_05*.6','r:creak3@.1*.6~.6']],
'relincho':[['o:horse-1*1.12'],['o:horse-1[0:.8]'],['o:horse-1*.78']],
'remo':[[AG+'splash_11*.8~.8'],['p:world/splash-2*.8'],['p:footstep/step-water-2*.6','r:creak1@.2~.3']],
'rio':[['o:water_flow-2'],[S2+'loop_water_03'],[AG+'loop_water_03']],
'sapo':[['p:nature/frog-croak-1'],['p:nature/frog-croak-3'],['o:frog-3']],
'segura':[['p:mechanic/ratchet-3*.6','r:creak2@.15*.8'],[WM+'wood_cracking_01*.7'],[RT+'Course Fabric 4[0:.7]']],
'sino':[['o:bell-5*.6'],['i:impactBell_heavy_001*.35','i:impactBell_heavy_001@1.6*.35'],[S1+'gong_02*.9']],
'socorro':[[C2+'human_03'],[C2+'human_05'],[C2+'human_07']],
'tecido':[['r:cloth4*1.4','r:cloth2@.12*1.5'],['p:jump/slide-1*1.3'],['l:Micro Pack - Paper Cutter/Cut Paper 3*.6[0:.6]']],
'tombo':[['p:hit/body-fall-1'],['p:hit/body-fall-3'],['p:jump/land-heavy-1','i:impactPunch_heavy_004~.5']],
'tromba':[['p:world/wind-2*.6[0:4]'],['p:nature/wind-loop-1*.6[0:4]',AG+'loop_water_02~.4[0:4]'],['o:roar-2*.4','o:wind-3*.8~.8[0:4]']],
'vela':[['o:wing_flap-1*.4'],['p:creature/bat-flap-2*.4'],[RT+'Course Fabric 1[0:.8]','o:wing_flap-2@.2*.5']],
}
