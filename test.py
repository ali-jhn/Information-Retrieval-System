from graphviz import Digraph

def create_basic_microservices_diagram():
    dot = Digraph(comment='Detailed Microservices Architecture')
    dot.attr(rankdir='TB', bgcolor='white')
    
    # Add title
    dot.attr(label='Detailed Microservices Architecture with Message Broker Communication')
    dot.attr(fontsize='20')

    # Define node styles
    dot.attr('node', shape='rectangle', style='rounded', fontname='Arial')
    
    # Color schemes
    auth_color = '#E1F5FE'      # Light Blue
    product_color = '#E8F5E9'   # Light Green
    order_color = '#FFF3E0'     # Light Orange
    rec_color = '#F3E5F5'       # Light Purple
    broker_color = '#FFEBEE'    # Light Red
    edge_colors = {
        'default': '#2196F3',   # Blue
        'auth': '#1976D2',      # Dark Blue
        'event': '#FF7043',     # Orange
        'validate': '#9C27B0'   # Purple
    }

    # Create Authentication Service cluster
    with dot.subgraph(name='cluster_auth') as auth:
        auth.attr(label='Authentication Service', style='rounded', bgcolor=auth_color)
        auth.node('auth_api', 'Auth API Gateway', color=edge_colors['auth'], style='filled,rounded', fillcolor='white')
        auth.node('auth_core', 'Auth Core Service\n- User Authentication\n- JWT Management\n- OAuth2 Provider', 
                 color=edge_colors['auth'], style='filled,rounded', fillcolor='white')
        auth.node('auth_db', 'User Database', shape='cylinder', color=edge_colors['auth'], 
                 style='filled', fillcolor='white')
        auth.edge('auth_api', 'auth_core', color=edge_colors['auth'])
        auth.edge('auth_core', 'auth_db', color=edge_colors['auth'])

    # Create Product Service cluster
    with dot.subgraph(name='cluster_product') as product:
        product.attr(label='Product Management Service', style='rounded', bgcolor=product_color)
        product.node('product_api', 'API Gateway', style='filled,rounded', fillcolor='white')
        product.node('product_core', 'Core Service\n- CRUD Operations\n- Inventory Management\n- Product Catalog', 
                    style='filled,rounded', fillcolor='white')
        product.node('product_db', 'Product Database', shape='cylinder', style='filled', fillcolor='white')
        product.edge('product_api', 'product_core', color=edge_colors['default'])
        product.edge('product_core', 'product_db', color=edge_colors['default'])

    # Create Order Service cluster
    with dot.subgraph(name='cluster_order') as order:
        order.attr(label='Order & Payment Service', style='rounded', bgcolor=order_color)
        order.node('order_api', 'API Gateway', style='filled,rounded', fillcolor='white')
        order.node('order_core', 'Order Processing\n- Order Management\n- Payment Processing', 
                  style='filled,rounded', fillcolor='white')
        order.node('payment_core', 'Payment Handler\n- Payment Gateway\n- Transaction Management', 
                  style='filled,rounded', fillcolor='white')
        order.node('order_db', 'Order Database', shape='cylinder', style='filled', fillcolor='white')
        order.edge('order_api', 'order_core', color=edge_colors['default'])
        order.edge('order_core', 'payment_core', color=edge_colors['default'])
        order.edge('order_core', 'order_db', color=edge_colors['default'])

    # Create Recommendation Service cluster
    with dot.subgraph(name='cluster_recommendation') as recommendation:
        recommendation.attr(label='Recommendation Service', style='rounded', bgcolor=rec_color)
        recommendation.node('rec_api', 'Recommendation API', style='filled,rounded', fillcolor='white')
        recommendation.node('rec_core', 'Recommendation Engine\n- User Preferences\n- Product Analysis\n- ML Models', 
                          style='filled,rounded', fillcolor='white')
        recommendation.node('rec_db', 'Recommendation Database', shape='cylinder', style='filled', fillcolor='white')
        recommendation.edge('rec_api', 'rec_core', color=edge_colors['default'])
        recommendation.edge('rec_core', 'rec_db', color=edge_colors['default'])

    # Create message broker with topics
    with dot.subgraph(name='cluster_broker') as broker:
        broker.attr(label='Message Broker (Kafka/RabbitMQ)', style='rounded', bgcolor=broker_color)
        broker.node('broker', 'Message Broker', shape='hexagon', style='filled', fillcolor='white')
        broker.node('product_topic', 'Product Updates Topic', style='filled', fillcolor='white')
        broker.node('order_topic', 'Order Events Topic', style='filled', fillcolor='white')
        broker.node('inventory_topic', 'Inventory Updates Topic', style='filled', fillcolor='white')
        broker.node('user_activity_topic', 'User Activity Topic', style='filled', fillcolor='white')
        broker.node('auth_topic', 'Auth Events Topic', style='filled', fillcolor='white')
        
        # Broker internal edges
        for topic in ['product_topic', 'order_topic', 'inventory_topic', 'user_activity_topic', 'auth_topic']:
            broker.edge('broker', topic, color=edge_colors['event'])

    # Add message flow connections with colors
    dot.edge('product_core', 'product_topic', 'Publish Product Updates', color=edge_colors['event'])
    dot.edge('product_topic', 'order_core', 'Subscribe to Product Updates', color=edge_colors['event'])
    dot.edge('product_topic', 'rec_core', 'Product Catalog Updates', color=edge_colors['event'])
    dot.edge('order_core', 'order_topic', 'Publish Order Events', color=edge_colors['event'])
    dot.edge('order_topic', 'product_core', 'Subscribe to Order Events', color=edge_colors['event'])
    dot.edge('order_topic', 'rec_core', 'Purchase History', color=edge_colors['event'])
    dot.edge('auth_core', 'auth_topic', 'User Auth Events', color=edge_colors['auth'])
    dot.edge('auth_topic', 'order_core', 'User Validation', color=edge_colors['auth'])
    dot.edge('auth_topic', 'product_core', 'Access Control', color=edge_colors['auth'])
    dot.edge('rec_core', 'user_activity_topic', 'User Preferences', color=edge_colors['event'])
    dot.edge('user_activity_topic', 'product_core', 'Personalization', color=edge_colors['event'])

    # Authentication validation edges
    dot.edge('product_api', 'auth_core', 'Validate Token', style='dotted', color=edge_colors['validate'])
    dot.edge('order_api', 'auth_core', 'Validate Token', style='dotted', color=edge_colors['validate'])
    dot.edge('rec_api', 'auth_core', 'Validate Token', style='dotted', color=edge_colors['validate'])
    
    dot.render('detailed_microservices', format='png', cleanup=True)


def create_kubernetes_diagram():
    dot = Digraph(comment='Kubernetes-based Microservices Architecture')
    dot.attr(rankdir='TB', bgcolor='white')
    
    # Color schemes
    k8s_colors = {
        'cluster': '#E3F2FD',    # Light Blue
        'ingress': '#2196F3',    # Blue
        'pod': '#4CAF50',        # Green
        'monitoring': '#F44336', # Red
        'broker': '#FF9800',     # Orange
        'config': '#9C27B0'      # Purple
    }

    # Add title
    dot.attr(label='Kubernetes-based Microservices Architecture')
    dot.attr(fontsize='20')

    # Create main cluster
    with dot.subgraph(name='cluster_k8s') as k8s:
        k8s.attr(label='Kubernetes Cluster', style='rounded', bgcolor=k8s_colors['cluster'])
        
        # Kubernetes Control Plane
        with k8s.subgraph(name='control_plane') as control:
            control.attr(label='Control Plane', style='rounded')
            control.node('api_server', 'API Server', shape='rectangle')
            control.node('scheduler', 'Scheduler', shape='rectangle')
            control.node('controller', 'Controller Manager', shape='rectangle')
            control.node('etcd', 'etcd', shape='cylinder')

        # Ingress and Load Balancing
        k8s.node('ingress', 'Ingress Controller\n(Load Balancer)\n- nginx\n- Service Type: LoadBalancer', 
                shape='diamond', style='filled', color=k8s_colors['ingress'], fillcolor='white')
        
        # Monitoring Stack with more detail
        k8s.node('monitoring', 'Monitoring Stack\n- Prometheus (Metrics)\n- Grafana (Dashboards)\n- Alert Manager\n- Node Exporter',
                shape='oval', style='filled', color=k8s_colors['monitoring'], fillcolor='white')

        # ConfigMaps and Secrets
        k8s.node('config', 'ConfigMaps & Secrets\n- DB Credentials\n- API Keys\n- Service Config',
                shape='note', style='filled', color=k8s_colors['config'], fillcolor='white')

        # Service Pods with more Kubernetes details
        k8s.node('product_pod', 'Product Management Pod\n- Deployment (3 replicas)\n- Service (ClusterIP)\n- PVC for Database\n- Resource Limits/Requests',
                shape='rectangle', style='filled,rounded', color=k8s_colors['pod'], fillcolor='white')
        
        k8s.node('order_pod', 'Order & Payment Pod\n- Deployment (3 replicas)\n- Service (ClusterIP)\n- PVC for Database\n- Resource Limits/Requests',
                shape='rectangle', style='filled,rounded', color=k8s_colors['pod'], fillcolor='white')
        
        k8s.node('auth_pod', 'Authentication Pod\n- Deployment (2 replicas)\n- Service (ClusterIP)\n- PVC for Database\n- Resource Limits/Requests',
                shape='rectangle', style='filled,rounded', color=k8s_colors['pod'], fillcolor='white')
        
        k8s.node('rec_pod', 'Recommendations Pod\n- Deployment (2 replicas)\n- Service (ClusterIP)\n- PVC for Database\n- Resource Limits/Requests',
                shape='rectangle', style='filled,rounded', color=k8s_colors['pod'], fillcolor='white')

        # Message Broker with Kubernetes details
        k8s.node('broker', 'Message Broker Pod\n(Kafka/RabbitMQ)\n- StatefulSet\n- Persistent Storage\n- Service (ClusterIP)',
                shape='diamond', style='filled', color=k8s_colors['broker'], fillcolor='white')

        # HPA (Horizontal Pod Autoscaler)
        k8s.node('hpa', 'Horizontal Pod Autoscaler\n- CPU/Memory based\n- Custom metrics', 
                shape='rectangle', style='filled', color=k8s_colors['config'], fillcolor='white')

        # Add connections
        # Control plane connections
        k8s.edge('api_server', 'scheduler')
        k8s.edge('api_server', 'controller')
        k8s.edge('api_server', 'etcd')

        # Ingress to services
        k8s.edge('ingress', 'product_pod', 'Service (ClusterIP)')
        k8s.edge('ingress', 'order_pod', 'Service (ClusterIP)')
        k8s.edge('ingress', 'auth_pod', 'Service (ClusterIP)')
        k8s.edge('ingress', 'rec_pod', 'Service (ClusterIP)')

        # Config connections
        k8s.edge('config', 'product_pod', style='dotted')
        k8s.edge('config', 'order_pod', style='dotted')
        k8s.edge('config', 'auth_pod', style='dotted')
        k8s.edge('config', 'rec_pod', style='dotted')

        # Monitoring connections
        k8s.edge('monitoring', 'product_pod', style='dotted')
        k8s.edge('monitoring', 'order_pod', style='dotted')
        k8s.edge('monitoring', 'auth_pod', style='dotted')
        k8s.edge('monitoring', 'rec_pod', style='dotted')

        # HPA connections
        k8s.edge('hpa', 'product_pod', style='dotted')
        k8s.edge('hpa', 'order_pod', style='dotted')
        k8s.edge('hpa', 'auth_pod', style='dotted')
        k8s.edge('hpa', 'rec_pod', style='dotted')

        # Message broker connections
        k8s.edge('product_pod', 'broker')
        k8s.edge('order_pod', 'broker')
        k8s.edge('auth_pod', 'broker')
        k8s.edge('rec_pod', 'broker')

    dot.render('kubernetes_microservices', format='png', cleanup=True)

if __name__ == '__main__':
    # Generate both diagrams
    # create_basic_microservices_diagram()
    create_kubernetes_diagram()
    print("Diagrams have been generated successfully!")
