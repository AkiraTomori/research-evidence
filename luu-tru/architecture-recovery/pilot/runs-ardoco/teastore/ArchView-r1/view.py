from graphviz import Digraph

g = Digraph('TeaStore', format='png')
g.attr(rankdir='TB', splines='spline', nodesep='0.6', ranksep='0.9', fontname='Helvetica',
       label='TeaStore - Static Structure: Components and Dependencies (Microservices, REST)',
       labelloc='t', fontsize='18')
g.attr('node', shape='box', style='filled', fontname='Helvetica', fontsize='11')
g.attr('edge', fontname='Helvetica', fontsize='9', arrowhead='normal')

g.node('webui', 'WebUI\n(JSP servlets, Front Controller/MVC)', fillcolor='#cfe8ff')
g.node('auth', 'Auth\n(session blob signing, BCrypt)', fillcolor='#d5f5d5')
g.node('rec', 'Recommender\n(Popularity, SlopeOne, OrderBased)', fillcolor='#d5f5d5')
g.node('img', 'Image\n(ImageProvider, caches, storage)', fillcolor='#d5f5d5')
g.node('pers', 'Persistence\n(JPA/EclipseLink, REST CRUD)', fillcolor='#d5f5d5')
g.node('reg', 'Registry\n(name->locations, heartbeats)', fillcolor='#ffe9b3')
g.node('rc', 'registryclient (shared library)\nRibbon load balancer, LoadBalanced*Operations,\nTrackingFilter, Tracing', fillcolor='#eeeeee')
g.node('ent', 'Entities (shared DTOs, SessionBlob)', fillcolor='#eeeeee')
g.node('db', 'MariaDB (teadb)', shape='cylinder', fillcolor='#f9d0d0')

# REST dependencies
g.edge('webui', 'auth', label='REST')
g.edge('webui', 'rec', label='REST (recommend, train)')
g.edge('webui', 'img', label='REST')
g.edge('webui', 'pers', label='REST')
g.edge('auth', 'pers', label='REST (user, order)')
g.edge('rec', 'pers', label='REST (orders)')
g.edge('img', 'pers', label='REST (products, categories)')
g.edge('pers', 'db', label='JDBC')

# Registry / shared library usage
for s in ['webui', 'auth', 'rec', 'img', 'pers']:
    g.edge(s, 'rc', style='dashed', color='gray40', label='uses' if s == 'webui' else '')
g.edge('rc', 'reg', label='register / heartbeat / lookup (REST)', color='#b36b00', fontcolor='#b36b00')

# Shared DTO dependencies
for s in ['webui', 'auth', 'rec', 'img', 'pers']:
    g.edge(s, 'ent', style='dotted', color='gray60', arrowhead='open')
g.edge('rc', 'ent', style='dotted', color='gray60', arrowhead='open')

# Legend
with g.subgraph(name='cluster_legend') as lg:
    lg.attr(label='Legend', style='dashed', fontsize='10')
    lg.node('l1', 'Service', fillcolor='#d5f5d5')
    lg.node('l2', 'Shared library', fillcolor='#eeeeee')
    lg.node('l3', 'Registry', fillcolor='#ffe9b3')
    lg.edge('l1', 'l2', label='REST (solid) / uses (dashed)', style='invis')

g.render('teastore_view', cleanup=True)