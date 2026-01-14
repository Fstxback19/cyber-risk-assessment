"""
Динамічна оцінка кіберризиків з машинним навчанням та мережевим аналізом
TechCorp Industries - Cyber Risk Assessment System
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import networkx as nx
from sklearn.ensemble import RandomForestRegressor, IsolationForest
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.cluster import KMeans
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Налаштування стилю графіків
plt.style.use('seaborn-v0_8-darkgrid')
plt.rcParams['figure.figsize'] = (12, 8)
plt.rcParams['font.size'] = 10

# ============================================================================
# 1. СТВОРЕННЯ КОРПОРАТИВНОЇ МЕРЕЖІ TechCorp Industries
# ============================================================================

class CorporateNetwork:
    """Клас для моделювання корпоративної мережі"""
    
    def __init__(self):
        self.assets = self._create_assets()
        self.network_graph = self._build_network()
        
    def _create_assets(self):
        """Створення різнотипних активів мережі"""
        assets = [
            # Критична інфраструктура
            {"id": "DC-01", "name": "Domain Controller Primary", "type": "domain_controller", 
             "criticality": 0.98, "os": "Windows Server 2022", "department": "IT", "location": "DataCenter-A"},
            {"id": "DC-02", "name": "Domain Controller Backup", "type": "domain_controller", 
             "criticality": 0.95, "os": "Windows Server 2022", "department": "IT", "location": "DataCenter-B"},
            
            # Сервери баз даних
            {"id": "DB-01", "name": "Production Database", "type": "database_server", 
             "criticality": 0.99, "os": "Linux Ubuntu 22.04", "department": "IT", "location": "DataCenter-A"},
            {"id": "DB-02", "name": "Analytics Database", "type": "database_server", 
             "criticality": 0.85, "os": "Linux Ubuntu 22.04", "department": "Analytics", "location": "DataCenter-A"},
            {"id": "DB-03", "name": "Backup Database", "type": "database_server", 
             "criticality": 0.80, "os": "Linux CentOS 8", "department": "IT", "location": "DataCenter-B"},
            
            # Веб-сервери
            {"id": "WEB-01", "name": "Corporate Website", "type": "web_server", 
             "criticality": 0.92, "os": "Linux Ubuntu 22.04", "department": "Marketing", "location": "DMZ"},
            {"id": "WEB-02", "name": "Customer Portal", "type": "web_server", 
             "criticality": 0.94, "os": "Linux Ubuntu 22.04", "department": "Sales", "location": "DMZ"},
            {"id": "WEB-03", "name": "Internal Wiki", "type": "web_server", 
             "criticality": 0.65, "os": "Linux Debian 11", "department": "HR", "location": "Internal"},
            
            # Поштові сервери
            {"id": "MAIL-01", "name": "Exchange Server", "type": "mail_server", 
             "criticality": 0.88, "os": "Windows Server 2022", "department": "IT", "location": "DataCenter-A"},
            
            # Файлові сервери
            {"id": "FILE-01", "name": "Corporate File Server", "type": "file_server", 
             "criticality": 0.82, "os": "Windows Server 2022", "department": "IT", "location": "DataCenter-A"},
            {"id": "FILE-02", "name": "HR Documents Server", "type": "file_server", 
             "criticality": 0.78, "os": "Windows Server 2019", "department": "HR", "location": "Internal"},
            
            # Мережеве обладнання
            {"id": "FW-01", "name": "Main Firewall", "type": "firewall", 
             "criticality": 0.97, "os": "FortiOS 7.2", "department": "Security", "location": "Perimeter"},
            {"id": "FW-02", "name": "Internal Firewall", "type": "firewall", 
             "criticality": 0.90, "os": "FortiOS 7.2", "department": "Security", "location": "Internal"},
            {"id": "SW-01", "name": "Core Switch", "type": "switch", 
             "criticality": 0.93, "os": "Cisco IOS", "department": "IT", "location": "DataCenter-A"},
            
            # Робочі станції (представники)
            {"id": "WS-IT-01", "name": "IT Admin Workstation", "type": "workstation", 
             "criticality": 0.75, "os": "Windows 11", "department": "IT", "location": "Office"},
            {"id": "WS-FIN-01", "name": "Finance Workstation", "type": "workstation", 
             "criticality": 0.72, "os": "Windows 11", "department": "Finance", "location": "Office"},
            {"id": "WS-DEV-01", "name": "Developer Workstation", "type": "workstation", 
             "criticality": 0.68, "os": "Linux Ubuntu 22.04", "department": "Development", "location": "Office"},
            
            # IoT та спеціалізовані пристрої
            {"id": "IOT-01", "name": "Security Cameras System", "type": "iot_device", 
             "criticality": 0.55, "os": "Embedded Linux", "department": "Security", "location": "Building"},
            {"id": "IOT-02", "name": "HVAC Control System", "type": "iot_device", 
             "criticality": 0.45, "os": "Embedded", "department": "Facilities", "location": "Building"},
            {"id": "PRINT-01", "name": "Network Printer Pool", "type": "printer", 
             "criticality": 0.35, "os": "Embedded", "department": "IT", "location": "Office"},
        ]
        return pd.DataFrame(assets)
    
    def _build_network(self):
        """Побудова мережевого графу зв'язків між активами"""
        G = nx.Graph()
        
        # Додаємо вузли
        for _, asset in self.assets.iterrows():
            G.add_node(asset['id'], **asset.to_dict())
        
        # Додаємо зв'язки (edges) на основі логічної топології
        connections = [
            # Firewall connections
            ("FW-01", "FW-02"), ("FW-01", "WEB-01"), ("FW-01", "WEB-02"),
            # Core switch connections
            ("FW-02", "SW-01"), ("SW-01", "DC-01"), ("SW-01", "DC-02"),
            ("SW-01", "DB-01"), ("SW-01", "DB-02"), ("SW-01", "DB-03"),
            ("SW-01", "MAIL-01"), ("SW-01", "FILE-01"), ("SW-01", "FILE-02"),
            # Domain controller dependencies
            ("DC-01", "DC-02"), ("DC-01", "MAIL-01"), ("DC-01", "FILE-01"),
            # Database connections
            ("DB-01", "WEB-02"), ("DB-02", "DB-01"),
            # Web server connections
            ("WEB-01", "WEB-02"), ("WEB-03", "SW-01"),
            # Workstation connections
            ("SW-01", "WS-IT-01"), ("SW-01", "WS-FIN-01"), ("SW-01", "WS-DEV-01"),
            # IoT connections
            ("SW-01", "IOT-01"), ("SW-01", "IOT-02"), ("SW-01", "PRINT-01"),
        ]
        G.add_edges_from(connections)
        
        return G


# ============================================================================
# 2. ГЕНЕРАЦІЯ БАЗИ ЗАГРОЗ CVE
# ============================================================================

class CVEThreatDatabase:
    """Клас для генерації та управління базою загроз CVE"""
    
    def __init__(self, num_cves=150):
        self.cves = self._generate_cves(num_cves)
        
    def _generate_cves(self, num_cves):
        """Генерація реалістичних CVE за останній рік"""
        np.random.seed(42)
        
        # Категорії вразливостей
        vuln_categories = {
            'Remote Code Execution': {'base_score': (7.0, 10.0), 'weight': 0.15},
            'SQL Injection': {'base_score': (6.5, 9.5), 'weight': 0.12},
            'Cross-Site Scripting': {'base_score': (4.0, 7.5), 'weight': 0.18},
            'Privilege Escalation': {'base_score': (6.0, 9.0), 'weight': 0.10},
            'Denial of Service': {'base_score': (5.0, 8.0), 'weight': 0.13},
            'Authentication Bypass': {'base_score': (7.0, 9.5), 'weight': 0.08},
            'Information Disclosure': {'base_score': (3.0, 7.0), 'weight': 0.14},
            'Buffer Overflow': {'base_score': (6.5, 10.0), 'weight': 0.05},
            'Path Traversal': {'base_score': (4.5, 8.0), 'weight': 0.05},
        }
        
        # Цільові системи
        target_systems = {
            'Windows Server': ['domain_controller', 'mail_server', 'file_server'],
            'Linux Server': ['database_server', 'web_server'],
            'Network Device': ['firewall', 'switch'],
            'Web Application': ['web_server'],
            'Database': ['database_server'],
            'Workstation': ['workstation'],
            'IoT Device': ['iot_device', 'printer'],
        }
        
        cves = []
        start_date = datetime.now() - timedelta(days=365)
        
        for i in range(num_cves):
            # Вибір категорії вразливості
            categories = list(vuln_categories.keys())
            weights = [vuln_categories[c]['weight'] for c in categories]
            category = np.random.choice(categories, p=weights)
            
            # Генерація CVSS score
            score_range = vuln_categories[category]['base_score']
            cvss_score = np.random.uniform(score_range[0], score_range[1])
            
            # Вибір цільової системи
            target_system = np.random.choice(list(target_systems.keys()))
            affected_types = target_systems[target_system]
            
            # Генерація дати
            days_ago = np.random.randint(0, 365)
            publish_date = start_date + timedelta(days=days_ago)
            
            # Генерація exploit availability
            exploit_available = np.random.random() < 0.3  # 30% мають експлойт
            
            cve = {
                'cve_id': f"CVE-2024-{10000 + i}",
                'category': category,
                'cvss_score': round(cvss_score, 1),
                'target_system': target_system,
                'affected_asset_types': affected_types,
                'publish_date': publish_date,
                'exploit_available': exploit_available,
                'patch_available': np.random.random() < 0.7,  # 70% мають патч
                'exploitability': np.random.uniform(0.3, 1.0) if exploit_available else np.random.uniform(0.1, 0.5),
                'impact': cvss_score / 10.0,
            }
            cves.append(cve)
        
        return pd.DataFrame(cves)
    
    def get_threats_for_asset(self, asset_type):
        """Отримання загроз для конкретного типу активу"""
        relevant_cves = self.cves[
            self.cves['affected_asset_types'].apply(lambda x: asset_type in x)
        ]
        return relevant_cves


# ============================================================================
# 3. СИСТЕМА ОЦІНКИ РИЗИКІВ
# ============================================================================

class RiskAssessmentEngine:
    """Механізм розрахунку ризиків за розширеною методологією"""
    
    def __init__(self, network: CorporateNetwork, cve_db: CVEThreatDatabase):
        self.network = network
        self.cve_db = cve_db
        self.risk_scores = None
        self.ml_model = None
        self.scaler = StandardScaler()
        
    def calculate_classical_risk(self, asset, threats):
        """
        Класичний розрахунок ризику: R = P(threat) × I(impact) × V(vulnerability) × E(exposure)
        """
        if len(threats) == 0:
            return 0.0
        
        # P(threat) - ймовірність загрози (на основі кількості та серйозності CVE)
        threat_probability = min(len(threats) / 20.0, 1.0) * threats['cvss_score'].mean() / 10.0
        
        # I(impact) - вплив (критичність активу)
        impact = asset['criticality']
        
        # V(vulnerability) - вразливість (на основі CVSS та наявності експлойтів)
        vulnerability = threats['cvss_score'].max() / 10.0
        exploit_factor = 1.2 if threats['exploit_available'].any() else 1.0
        vulnerability *= exploit_factor
        vulnerability = min(vulnerability, 1.0)
        
        # E(exposure) - експозиція (на основі розташування в мережі)
        exposure_map = {
            'DMZ': 0.95, 'Perimeter': 0.90, 'DataCenter-A': 0.75,
            'DataCenter-B': 0.70, 'Internal': 0.60, 'Office': 0.50, 'Building': 0.40
        }
        exposure = exposure_map.get(asset['location'], 0.5)
        
        # Розрахунок класичного ризику
        classical_risk = threat_probability * impact * vulnerability * exposure
        
        return min(classical_risk, 1.0)
    
    def calculate_network_centrality_factor(self, asset_id):
        """Розрахунок фактору мережевої центральності"""
        G = self.network.network_graph
        
        # Різні метрики центральності
        degree_cent = nx.degree_centrality(G).get(asset_id, 0)
        betweenness_cent = nx.betweenness_centrality(G).get(asset_id, 0)
        closeness_cent = nx.closeness_centrality(G).get(asset_id, 0)
        
        # Комбінована метрика
        centrality_factor = (degree_cent * 0.4 + betweenness_cent * 0.35 + closeness_cent * 0.25)
        
        return centrality_factor
    
    def get_seasonal_adjustment(self):
        """Сезонне коригування (більше атак у певні періоди)"""
        month = datetime.now().month
        # Більше атак наприкінці року та на початку
        seasonal_factors = {
            1: 1.15, 2: 1.05, 3: 1.00, 4: 0.95, 5: 0.95, 6: 0.90,
            7: 0.85, 8: 0.85, 9: 1.00, 10: 1.05, 11: 1.15, 12: 1.20
        }
        return seasonal_factors.get(month, 1.0)
    
    def prepare_ml_features(self):
        """Підготовка ознак для ML моделі"""
        features_list = []
        
        for _, asset in self.network.assets.iterrows():
            threats = self.cve_db.get_threats_for_asset(asset['type'])
            
            features = {
                'asset_id': asset['id'],
                'criticality': asset['criticality'],
                'threat_count': len(threats),
                'max_cvss': threats['cvss_score'].max() if len(threats) > 0 else 0,
                'avg_cvss': threats['cvss_score'].mean() if len(threats) > 0 else 0,
                'exploit_ratio': threats['exploit_available'].mean() if len(threats) > 0 else 0,
                'patch_ratio': threats['patch_available'].mean() if len(threats) > 0 else 0,
                'network_centrality': self.calculate_network_centrality_factor(asset['id']),
                'classical_risk': self.calculate_classical_risk(asset, threats),
            }
            
            # One-hot encoding для типу активу
            for asset_type in self.network.assets['type'].unique():
                features[f'type_{asset_type}'] = 1 if asset['type'] == asset_type else 0
            
            # One-hot encoding для локації
            for location in self.network.assets['location'].unique():
                features[f'loc_{location}'] = 1 if asset['location'] == location else 0
                
            features_list.append(features)
        
        return pd.DataFrame(features_list)
    
    def train_ml_model(self, features_df):
        """Навчання ML моделі (Random Forest) для прогнозування ризиків"""
        # Симуляція "справжніх" ризиків для навчання (з шумом)
        np.random.seed(42)
        y = features_df['classical_risk'] * (1 + np.random.normal(0, 0.15, len(features_df)))
        y = np.clip(y, 0, 1)
        
        # Підготовка features
        feature_cols = [c for c in features_df.columns if c not in ['asset_id', 'classical_risk']]
        X = features_df[feature_cols]
        
        # Масштабування
        X_scaled = self.scaler.fit_transform(X)
        
        # Розділення на train/test
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y, test_size=0.2, random_state=42
        )
        
        # Навчання Random Forest
        self.ml_model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            min_samples_split=2,
            random_state=42
        )
        self.ml_model.fit(X_train, y_train)
        
        # Оцінка моделі
        y_pred = self.ml_model.predict(X_test)
        mse = mean_squared_error(y_test, y_pred)
        r2 = r2_score(y_test, y_pred)
        
        print(f"ML Model Performance:")
        print(f"  - MSE: {mse:.4f}")
        print(f"  - R² Score: {r2:.4f}")
        
        # Feature importance
        feature_importance = pd.DataFrame({
            'feature': feature_cols,
            'importance': self.ml_model.feature_importances_
        }).sort_values('importance', ascending=False)
        
        return feature_importance
    
    def calculate_final_risks(self):
        """
        Розрахунок фінального ризику:
        final_risk = (classical_risk × 0.6) + (ml_risk × 0.4) × seasonal_adjustment
        """
        features_df = self.prepare_ml_features()
        feature_importance = self.train_ml_model(features_df)
        
        # Прогнозування ML ризику
        feature_cols = [c for c in features_df.columns if c not in ['asset_id', 'classical_risk']]
        X = features_df[feature_cols]
        X_scaled = self.scaler.transform(X)
        ml_risks = self.ml_model.predict(X_scaled)
        
        # Сезонне коригування
        seasonal_adj = self.get_seasonal_adjustment()
        
        # Фінальний розрахунок
        results = []
        for i, (_, asset) in enumerate(self.network.assets.iterrows()):
            classical_risk = features_df.iloc[i]['classical_risk']
            ml_risk = ml_risks[i]
            
            # Формула: final_risk = (classical_risk × 0.6) + (ml_risk × 0.4) × seasonal_adjustment
            final_risk = ((classical_risk * 0.6) + (ml_risk * 0.4)) * seasonal_adj
            final_risk = min(final_risk, 1.0)
            
            results.append({
                'asset_id': asset['id'],
                'asset_name': asset['name'],
                'asset_type': asset['type'],
                'criticality': asset['criticality'],
                'location': asset['location'],
                'classical_risk': round(classical_risk, 3),
                'ml_risk': round(ml_risk, 3),
                'seasonal_adjustment': seasonal_adj,
                'final_risk': round(final_risk, 3),
                'risk_level': self._get_risk_level(final_risk),
                'network_centrality': features_df.iloc[i]['network_centrality'],
            })
        
        self.risk_scores = pd.DataFrame(results)
        return self.risk_scores, feature_importance


    def _get_risk_level(self, risk_score):
        """Визначення рівня ризику"""
        if risk_score >= 0.8:
            return 'Critical'
        elif risk_score >= 0.6:
            return 'High'
        elif risk_score >= 0.4:
            return 'Medium'
        elif risk_score >= 0.2:
            return 'Low'
        else:
            return 'Minimal'


# ============================================================================
# 4. КЛАСТЕРНИЙ АНАЛІЗ ТА ВИЯВЛЕННЯ АНОМАЛІЙ
# ============================================================================

class ClusteringAnalysis:
    """Кластерний аналіз активів та виявлення аномалій"""
    
    def __init__(self, risk_scores: pd.DataFrame):
        self.risk_scores = risk_scores
        self.clusters = None
        self.anomalies = None
        
    def perform_clustering(self, n_clusters=4):
        """K-Means кластеризація активів"""
        # Підготовка даних для кластеризації
        features = self.risk_scores[['criticality', 'classical_risk', 'ml_risk', 
                                      'final_risk', 'network_centrality']].values
        
        scaler = StandardScaler()
        features_scaled = scaler.fit_transform(features)
        
        # K-Means кластеризація
        kmeans = KMeans(n_clusters=n_clusters, random_state=42, n_init=10)
        self.risk_scores['cluster'] = kmeans.fit_predict(features_scaled)
        
        # Аналіз кластерів
        cluster_analysis = self.risk_scores.groupby('cluster').agg({
            'final_risk': ['mean', 'std', 'count'],
            'criticality': 'mean',
            'asset_type': lambda x: x.mode().iloc[0] if len(x) > 0 else 'N/A'
        }).round(3)
        
        # Присвоєння назв кластерам
        cluster_names = {
            0: 'Low Risk Assets',
            1: 'Medium Risk Infrastructure', 
            2: 'High Risk Servers',
            3: 'Critical Infrastructure'
        }
        
        # Сортування кластерів за ризиком
        cluster_risks = self.risk_scores.groupby('cluster')['final_risk'].mean().sort_values()
        cluster_mapping = {old: new for new, old in enumerate(cluster_risks.index)}
        self.risk_scores['cluster'] = self.risk_scores['cluster'].map(cluster_mapping)
        
        return cluster_analysis
    
    def detect_anomalies(self, contamination=0.1):
        """Виявлення аномалій за допомогою Isolation Forest"""
        features = self.risk_scores[['criticality', 'classical_risk', 'ml_risk', 
                                      'final_risk', 'network_centrality']].values
        
        scaler = StandardScaler()
        features_scaled = scaler.fit_transform(features)
        
        # Isolation Forest
        iso_forest = IsolationForest(
            contamination=contamination,
            random_state=42,
            n_estimators=100
        )
        
        anomaly_labels = iso_forest.fit_predict(features_scaled)
        anomaly_scores = iso_forest.decision_function(features_scaled)
        
        self.risk_scores['is_anomaly'] = anomaly_labels == -1
        self.risk_scores['anomaly_score'] = anomaly_scores
        
        anomalies = self.risk_scores[self.risk_scores['is_anomaly']]
        
        return anomalies


# ============================================================================
# 5. ВІЗУАЛІЗАЦІЯ
# ============================================================================

class RiskVisualization:
    """Комплексна система візуалізації ризиків"""
    
    def __init__(self, network: CorporateNetwork, risk_scores: pd.DataFrame, 
                 cve_db: CVEThreatDatabase, feature_importance: pd.DataFrame):
        self.network = network
        self.risk_scores = risk_scores
        self.cve_db = cve_db
        self.feature_importance = feature_importance
        
    def create_comprehensive_dashboard(self, save_path='/mnt/user-data/outputs/cyber_risk_dashboard.png'):
        """Створення комплексного дашборду"""
        fig = plt.figure(figsize=(20, 16))
        
        # 1. Мережевий граф ризиків
        ax1 = fig.add_subplot(2, 3, 1)
        self._plot_network_graph(ax1)
        
        # 2. Розподіл ризиків за типами активів
        ax2 = fig.add_subplot(2, 3, 2)
        self._plot_risk_by_asset_type(ax2)
        
        # 3. Порівняння класичного та ML ризику
        ax3 = fig.add_subplot(2, 3, 3)
        self._plot_classical_vs_ml(ax3)
        
        # 4. Теплова карта ризиків
        ax4 = fig.add_subplot(2, 3, 4)
        self._plot_risk_heatmap(ax4)
        
        # 5. Feature Importance
        ax5 = fig.add_subplot(2, 3, 5)
        self._plot_feature_importance(ax5)
        
        # 6. Кластерний аналіз
        ax6 = fig.add_subplot(2, 3, 6)
        self._plot_clusters(ax6)
        
        plt.suptitle('TechCorp Industries - Cyber Risk Assessment Dashboard', 
                     fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        print(f"Dashboard saved to: {save_path}")
        
    def _plot_network_graph(self, ax):
        """Візуалізація мережевого графу з ризиками"""
        G = self.network.network_graph
        
        # Кольори на основі ризику
        risk_dict = dict(zip(self.risk_scores['asset_id'], self.risk_scores['final_risk']))
        node_colors = [risk_dict.get(node, 0.5) for node in G.nodes()]
        
        # Розміри на основі критичності
        crit_dict = dict(zip(self.risk_scores['asset_id'], self.risk_scores['criticality']))
        node_sizes = [crit_dict.get(node, 0.5) * 800 + 200 for node in G.nodes()]
        
        pos = nx.spring_layout(G, k=2, iterations=50, seed=42)
        
        nodes = nx.draw_networkx_nodes(G, pos, node_color=node_colors, 
                                        node_size=node_sizes, cmap=plt.cm.RdYlGn_r, ax=ax)
        nx.draw_networkx_edges(G, pos, alpha=0.3, ax=ax)
        nx.draw_networkx_labels(G, pos, font_size=6, ax=ax)
        
        plt.colorbar(nodes, ax=ax, label='Risk Score')
        ax.set_title('Network Topology & Risk Distribution', fontweight='bold')
        ax.axis('off')
        
    def _plot_risk_by_asset_type(self, ax):
        """Розподіл ризиків за типами активів"""
        risk_by_type = self.risk_scores.groupby('asset_type')['final_risk'].agg(['mean', 'std']).reset_index()
        risk_by_type = risk_by_type.sort_values('mean', ascending=True)
        
        colors = plt.cm.RdYlGn_r(risk_by_type['mean'] / risk_by_type['mean'].max())
        
        bars = ax.barh(risk_by_type['asset_type'], risk_by_type['mean'], 
                       xerr=risk_by_type['std'], color=colors, capsize=3)
        
        ax.set_xlabel('Average Risk Score')
        ax.set_title('Risk Distribution by Asset Type', fontweight='bold')
        ax.set_xlim(0, 1)
        
    def _plot_classical_vs_ml(self, ax):
        """Порівняння класичного та ML ризику"""
        ax.scatter(self.risk_scores['classical_risk'], self.risk_scores['ml_risk'],
                   c=self.risk_scores['final_risk'], cmap='RdYlGn_r', 
                   s=self.risk_scores['criticality'] * 200, alpha=0.7)
        
        # Діагональна лінія
        ax.plot([0, 1], [0, 1], 'k--', alpha=0.3, label='Equal Risk')
        
        ax.set_xlabel('Classical Risk Score')
        ax.set_ylabel('ML-Predicted Risk Score')
        ax.set_title('Classical vs ML Risk Comparison', fontweight='bold')
        ax.legend()
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        
    def _plot_risk_heatmap(self, ax):
        """Теплова карта ризиків"""
        pivot_data = self.risk_scores.pivot_table(
            values='final_risk', 
            index='asset_type', 
            columns='location', 
            aggfunc='mean'
        ).fillna(0)
        
        sns.heatmap(pivot_data, annot=True, fmt='.2f', cmap='RdYlGn_r', 
                    ax=ax, vmin=0, vmax=1, cbar_kws={'label': 'Risk Score'})
        ax.set_title('Risk Heatmap: Asset Type vs Location', fontweight='bold')
        
    def _plot_feature_importance(self, ax):
        """Важливість ознак ML моделі"""
        top_features = self.feature_importance.head(10)
        
        colors = plt.cm.Blues(np.linspace(0.4, 0.9, len(top_features)))
        
        ax.barh(top_features['feature'], top_features['importance'], color=colors)
        ax.set_xlabel('Importance Score')
        ax.set_title('Top 10 ML Feature Importance', fontweight='bold')
        
    def _plot_clusters(self, ax):
        """Візуалізація кластерів"""
        scatter = ax.scatter(self.risk_scores['criticality'], 
                            self.risk_scores['final_risk'],
                            c=self.risk_scores['cluster'], 
                            cmap='viridis', s=100, alpha=0.7)
        
        # Позначення аномалій
        anomalies = self.risk_scores[self.risk_scores['is_anomaly']]
        ax.scatter(anomalies['criticality'], anomalies['final_risk'],
                   facecolors='none', edgecolors='red', s=200, linewidths=2,
                   label='Anomalies')
        
        ax.set_xlabel('Asset Criticality')
        ax.set_ylabel('Final Risk Score')
        ax.set_title('Asset Clusters & Anomaly Detection', fontweight='bold')
        ax.legend()
        plt.colorbar(scatter, ax=ax, label='Cluster')
        
    def create_detailed_report(self, save_path='/mnt/user-data/outputs/risk_report.csv'):
        """Створення детального звіту"""
        self.risk_scores.to_csv(save_path, index=False)
        print(f"Detailed report saved to: {save_path}")
        
    def create_cve_analysis(self, save_path='/mnt/user-data/outputs/cve_analysis.png'):
        """Аналіз CVE бази"""
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        
        # 1. Розподіл CVSS scores
        ax1 = axes[0, 0]
        ax1.hist(self.cve_db.cves['cvss_score'], bins=20, color='steelblue', edgecolor='black')
        ax1.set_xlabel('CVSS Score')
        ax1.set_ylabel('Count')
        ax1.set_title('Distribution of CVSS Scores', fontweight='bold')
        ax1.axvline(x=7.0, color='orange', linestyle='--', label='High Severity Threshold')
        ax1.axvline(x=9.0, color='red', linestyle='--', label='Critical Threshold')
        ax1.legend()
        
        # 2. CVE за категоріями
        ax2 = axes[0, 1]
        category_counts = self.cve_db.cves['category'].value_counts()
        ax2.pie(category_counts, labels=category_counts.index, autopct='%1.1f%%', startangle=90)
        ax2.set_title('CVE Distribution by Category', fontweight='bold')
        
        # 3. Exploit availability
        ax3 = axes[1, 0]
        exploit_data = self.cve_db.cves.groupby('category')['exploit_available'].mean()
        exploit_data.sort_values().plot(kind='barh', ax=ax3, color='coral')
        ax3.set_xlabel('Exploit Availability Rate')
        ax3.set_title('Exploit Availability by Vulnerability Type', fontweight='bold')
        
        # 4. CVE timeline
        ax4 = axes[1, 1]
        self.cve_db.cves['month'] = self.cve_db.cves['publish_date'].dt.to_period('M')
        monthly_cves = self.cve_db.cves.groupby('month').size()
        monthly_cves.plot(kind='line', ax=ax4, marker='o', color='green')
        ax4.set_xlabel('Month')
        ax4.set_ylabel('Number of CVEs')
        ax4.set_title('CVE Publications Over Time', fontweight='bold')
        ax4.tick_params(axis='x', rotation=45)
        
        plt.suptitle('CVE Threat Database Analysis', fontsize=14, fontweight='bold')
        plt.tight_layout()
        plt.savefig(save_path, dpi=150, bbox_inches='tight', facecolor='white')
        plt.close()
        print(f"CVE analysis saved to: {save_path}")


# ============================================================================
# 6. ГОЛОВНА ФУНКЦІЯ
# ============================================================================

def main():
    print("=" * 70)
    print("TechCorp Industries - Dynamic Cyber Risk Assessment System")
    print("=" * 70)
    print()
    
    # 1. Створення корпоративної мережі
    print("[1/6] Creating corporate network...")
    network = CorporateNetwork()
    print(f"      Created {len(network.assets)} assets")
    print(f"      Network has {network.network_graph.number_of_edges()} connections")
    print()
    
    # 2. Генерація бази загроз CVE
    print("[2/6] Generating CVE threat database...")
    cve_db = CVEThreatDatabase(num_cves=150)
    print(f"      Generated {len(cve_db.cves)} CVE entries")
    print(f"      Average CVSS Score: {cve_db.cves['cvss_score'].mean():.2f}")
    print()
    
    # 3. Розрахунок ризиків
    print("[3/6] Calculating risk scores...")
    risk_engine = RiskAssessmentEngine(network, cve_db)
    risk_scores, feature_importance = risk_engine.calculate_final_risks()
    print()
    
    # 4. Кластерний аналіз та виявлення аномалій
    print("[4/6] Performing clustering and anomaly detection...")
    clustering = ClusteringAnalysis(risk_scores)
    cluster_analysis = clustering.perform_clustering(n_clusters=4)
    anomalies = clustering.detect_anomalies(contamination=0.15)
    print(f"      Identified {len(anomalies)} anomalous assets")
    print()
    
    # 5. Оновлення risk_scores з результатами кластеризації
    risk_scores = clustering.risk_scores
    
    # 6. Візуалізація
    print("[5/6] Creating visualizations...")
    viz = RiskVisualization(network, risk_scores, cve_db, feature_importance)
    viz.create_comprehensive_dashboard()
    viz.create_cve_analysis()
    viz.create_detailed_report()
    print()
    
    # 7. Виведення результатів
    print("[6/6] Risk Assessment Results")
    print("-" * 70)
    
    # Топ-5 найризикованіших активів
    print("\n🔴 TOP 5 HIGHEST RISK ASSETS:")
    top_risks = risk_scores.nlargest(5, 'final_risk')[
        ['asset_id', 'asset_name', 'classical_risk', 'ml_risk', 'final_risk', 'risk_level']
    ]
    print(top_risks.to_string(index=False))
    
    # Статистика за рівнями ризику
    print("\n📊 RISK LEVEL DISTRIBUTION:")
    risk_distribution = risk_scores['risk_level'].value_counts()
    for level, count in risk_distribution.items():
        print(f"   {level}: {count} assets")
    
    # Аномалії
    if len(anomalies) > 0:
        print("\n⚠️  DETECTED ANOMALIES:")
        print(anomalies[['asset_id', 'asset_name', 'final_risk', 'anomaly_score']].to_string(index=False))
    
    # Порівняння класичного та ML підходів
    print("\n📈 CLASSICAL vs ML RISK COMPARISON:")
    print(f"   Average Classical Risk: {risk_scores['classical_risk'].mean():.3f}")
    print(f"   Average ML Risk: {risk_scores['ml_risk'].mean():.3f}")
    print(f"   Average Final Risk: {risk_scores['final_risk'].mean():.3f}")
    print(f"   Correlation: {risk_scores['classical_risk'].corr(risk_scores['ml_risk']):.3f}")
    
    print("\n" + "=" * 70)
    print("Assessment complete! Check output files for detailed results.")
    print("=" * 70)
    
    return risk_scores, feature_importance, anomalies


if __name__ == "__main__":
    risk_scores, feature_importance, anomalies = main()
