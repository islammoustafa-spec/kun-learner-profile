import sys,importlib.util
spec=importlib.util.spec_from_file_location('t','/home/user/kun-learner-profile/work/tools.py')
src=open('/home/user/kun-learner-profile/work/tools.py').read().replace('> 45','> %s'%sys.argv[5])
ns={'__name__':'t','__file__':'/home/user/kun-learner-profile/work/tools.py'}; exec(compile(src,'t','exec'),ns)
ns['cut'](sys.argv[1],sys.argv[2],sys.argv[3],sys.argv[4],dens=False)
