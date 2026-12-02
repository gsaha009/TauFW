from TauFW.PicoProducer.storage.Sample import MC as M
from TauFW.PicoProducer.storage.Sample import Data as D

storage  = None
url      = "root://cms-xrd-global.cern.ch/" #"root://eosuser.cern.ch/"
filelist = None
opts     = "useT1=False,dojec=False"
opts_dy  = opts+",zpt=True"
opts_tt  = opts+",toppt=True"

samples  = [  
    # DRELL-YAN

    ## DYto2L (Inclusive)
    M('DY','DYto2L-0J-MLL-50',
      "/DYto2L-2Jets_MLL-50_0J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_dy),
    M('DY','DYto2L-1J-MLL-50',
      "/DYto2L-2Jets_MLL-50_1J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_dy),
    M('DY','DYto2L-2J-MLL-50',
      "/DYto2L-2Jets_MLL-50_2J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_dy),

    #W+Jets
    M('WJ','WtoLNu-0Jets',
      "/WtoLNu-2Jets_0J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('WJ','WtoLNu-1Jets',
      "/WtoLNu-2Jets_1J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('WJ','WtoLNu-2Jets',
      "/WtoLNu-2Jets_2J_TuneCP5_13p6TeV_amcatnloFXFX-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),

    
    # TTBAR
    M('TT','TTto2L2Nu',
      "/TTto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      "/TTto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-JMENano12p5_132X_mcRun3_2023_realistic_v5-v1/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_tt),
    M('TT','TTtoLNu2Q',
      "/TTtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      "/TTtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-JMENano12p5_132X_mcRun3_2023_realistic_v5-v1/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_tt),
    M('TT','TTto4Q',
      "/TTto4Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      "/TTto4Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-JMENano12p5_132X_mcRun3_2023_realistic_v5-v1/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts_tt), 


    # SINGLE TOP
    M('ST','TBbarQ_t-channel',
      "/TBbarQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v7/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('ST','TbarBQ_t-channel',
      "/TbarBQtoLNu-t-channel-4FS_TuneCP5_13p6TeV_powheg-madspin-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v7/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('ST','TWminustoLNu2Q',
      "/TWminustoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts), 
    M('ST','TWminusto2L2Nu',
      "/TWminusto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('ST','TbarWplustoLNu2Q',
      "/TbarWplustoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v6/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('ST','TbarWplusto2L2Nu',
      "/TbarWplusto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),  


    # DIBOSON
    M('VV','WWto2L2Nu',
      "/WWto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','WWto4Q',
      "/WWto4Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v4/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','WWtoLNu2Q',
      "/WWtoLNu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','ZZto2L2Nu',
      "/ZZto2L2Nu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','ZZto2L2Q',
      "/ZZto2L2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','ZZto2Nu2Q',
      "/ZZto2Nu2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','ZZto4L',
      "/ZZto4L_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','WZto2L2Q',
      "/WZto2L2Q_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v3/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),
    M('VV','WZto3LNu',
      "/WZto3LNu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v14-v2/NANOAODSIM",
      "/WZto3LNu_TuneCP5_13p6TeV_powheg-pythia8/Run3Summer23NanoAODv12-130X_mcRun3_2023_realistic_v15_ext1-v2/NANOAODSIM",
      store=storage,url=url,files=filelist,opts=opts),

    
    # TriBoson
    #M('VVV','WWW',
    #  "/WWW_4F_TuneCP5_13p6TeV_amcatnlo-madspin-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM",
    #  store=storage,url=url,files=filelist,opts=opts),
    #M('VVV','WWZ',
    #  "/WWZ_4F_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM",
    #  store=storage,url=url,files=filelist,opts=opts),
    #M('VVV','WZZ',
    #  "/WZZ_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM",
    #  store=storage,url=url,files=filelist,opts=opts),
    #M('VVV','ZZZ',
    #  "/ZZZ_TuneCP5_13p6TeV_amcatnlo-pythia8/Run3Summer22EENanoAODv12-130X_mcRun3_2022_realistic_postEE_v6-v2/NANOAODSIM",
    #  store=storage,url=url,files=filelist,opts=opts),

    
    # SINGLE MUON
    D('Data','Muon0_v1',
      "/Muon0/Run2023C-22Sep2023_v1-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon0_v2',
      "/Muon0/Run2023C-22Sep2023_v2-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon0_v3',
      "/Muon0/Run2023C-22Sep2023_v3-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon0_v4',
      "/Muon0/Run2023C-22Sep2023_v4-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon1_v1',
      "/Muon1/Run2023C-22Sep2023_v1-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon1_v2',
      "/Muon1/Run2023C-22Sep2023_v2-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon1_v3',
      "/Muon1/Run2023C-22Sep2023_v3-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
    D('Data','Muon1_v4',
      "/Muon1/Run2023C-22Sep2023_v4-v1/NANOAOD",
      store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'mutau','mumu','emu','mumutau','mumettau']),
  
    # SINGLE ELECTRON
    #D('Data','EGamma0_v1',"/EGamma0/Run2023C-22Sep2023_v1-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma0_v2',"/EGamma0/Run2023C-22Sep2023_v2-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma0_v3',"/EGamma0/Run2023C-22Sep2023_v3-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma0_v4',"/EGamma0/Run2023C-22Sep2023_v4-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma1_v1',"/EGamma1/Run2023C-22Sep2023_v1-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma1_v2',"/EGamma1/Run2023C-22Sep2023_v2-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma1_v3',"/EGamma1/Run2023C-22Sep2023_v3-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    #D('Data','EGamma1_v4',"/EGamma1/Run2023C-22Sep2023_v4-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'etau','ee','eetau']),
    
    # TAU
    #D('Data','Tau_v1',"/Tau/Run2023C-22Sep2023_v1-v2/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'tautau']),
    #D('Data','Tau_v2',"/Tau/Run2023C-22Sep2023_v2-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'tautau']),
    #D('Data','Tau_v3',"/Tau/Run2023C-22Sep2023_v3-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'tautau']),
    #D('Data','Tau_v4',"/Tau/Run2023C-22Sep2023_v4-v1/NANOAOD",
    #  store=storage,url=url,files=filelist,opts=opts,channels=["skim*",'tautau']),
]
