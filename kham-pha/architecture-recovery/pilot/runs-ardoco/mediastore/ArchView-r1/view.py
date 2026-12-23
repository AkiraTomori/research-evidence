from graphviz import Digraph

g = Digraph('MediaStore', format='png')
g.attr(rankdir='TB', splines='ortho', nodesep='0.5', ranksep='0.8', fontname='Helvetica')
g.attr('node', shape='box', style='filled', fillcolor='#E8F0FE', fontname='Helvetica', fontsize='11')
g.attr('edge', fontname='Helvetica', fontsize='9', arrowhead='vee')

# Web tier
g.node('web', 'mediastore.web\n(JSF/PrimeFaces WAR)', fillcolor='#FFF2CC')

# Facade
g.node('facade', 'ejb.facade\n(FacadeImpl)', fillcolor='#D5E8D4')

# User side
g.node('user', 'ejb.usermanagement', fillcolor='#D5E8D4')
g.node('userdb', 'ejb.userdbadapter', fillcolor='#D5E8D4')
g.node('db', 'Database\n(JPA / jdbc/Mediastore)', shape='cylinder', fillcolor='#F8CECC')

# Media side
g.node('media', 'ejb.mediamanagement', fillcolor='#D5E8D4')
g.node('packaging', 'ejb.packaging', fillcolor='#D5E8D4')

# Download chain
g.node('cache', 'ejb.cache', fillcolor='#DAE8FC')
g.node('reenc', 'ejb.reencoder', fillcolor='#DAE8FC')
g.node('tagwm', 'ejb.tagwatermarking', fillcolor='#DAE8FC')
g.node('audiowm', 'ejb.audiowatermarking', fillcolor='#DAE8FC')
g.node('access', 'ejb.mediaaccess', fillcolor='#D5E8D4')
g.node('fs', 'File System\n(audio storage)', shape='folder', fillcolor='#F8CECC')

# Shared library
g.node('basic', 'mediastore.basic\n(interfaces, BaseEJB, config,\nutils, data classes)', fillcolor='#E1D5E7')
g.node('cfg', 'ejbconfig.xml\n(runtime wiring)', shape='note', fillcolor='#FFFFFF')

# Dependencies
g.edge('web', 'facade', label='IFacade')
g.edge('facade', 'user', label='IUserManagement')
g.edge('facade', 'media', label='IMediaManagement')
g.edge('user', 'userdb', label='IUserDBAdapter')
g.edge('userdb', 'db', label='JPA')
g.edge('media', 'packaging', label='IPackaging')
g.edge('media', 'access', label='IMediaAccess\n(upload)')
g.edge('media', 'cache', label='IDownload', style='bold')

# Pluggable chain (order configurable)
g.edge('cache', 'reenc', label='next IDownload', style='dashed')
g.edge('reenc', 'tagwm', label='next IDownload', style='dashed')
g.edge('tagwm', 'audiowm', label='next IDownload', style='dashed')
g.edge('audiowm', 'access', label='IDownloadMediaAccess', style='dashed')
g.edge('access', 'db', label='JPA metadata')
g.edge('access', 'fs', label='file I/O')

# Shared library & config
g.edge('web', 'basic', style='dotted', constraint='false')
g.edge('facade', 'basic', style='dotted', constraint='false')
g.edge('media', 'basic', style='dotted', constraint='false', label='uses')
g.edge('basic', 'cfg', label='XStream load', style='dotted')

# Legend-free: keep to specified "no legend"
g.render('mediastore_architecture', cleanup=True)