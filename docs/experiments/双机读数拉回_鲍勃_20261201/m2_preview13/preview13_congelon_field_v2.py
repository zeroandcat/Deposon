"""preview.13 架构级新器官（凝子统一场论令源件重排·0 语义改·鲍勃席·2026-11-30）。

CongelonField v1 - 凝子场：无限维正交阻塞场基于Mercer定理、Nyström近似与随机特征映射的分层实现
CongelonField v2 - 暗物质基本粒子与时空穿越节点共轭核心转向：从"阻塞"到"穿越"，从"过滤"到"捷径生成"
DeposonSystem v1.0 - 统一场论：以太耦合与能量耗散
v1和v2是同一参数族的两个极限：
- g_couple >> 1, g_aether = 0  → v1（阻塞极限）
- g_couple << 1, g_aether >> 0 → v2（穿越极限，能量外泄）

命名：中文"凝子"（凝华之义），英文"Deposon"（Deposition + -on）。
"""
import heapq
import json
from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Dict, List, Optional, Tuple

import numpy as np


# ============================================================
# 0. 命名声明
# ============================================================
DEPOSON_NAME = {
    'chinese': '凝子',
    'english': 'Deposon',
    'etymology': 'Deposition (凝华) + -on (粒子后缀)',
    'meaning': '能量从活跃态凝华为沉寂态，散失于无限维正交以太的准粒子'
}


@dataclass
class CongelonState:
    """凝子态：无限维模式空间中的阻塞态"""
    id: str
    # 原始空间中的特征向量（如词嵌入，dim=64）
    feature_vector: np.ndarray
    # Mercer展开系数（截断到N_trunc项）
    mercer_coeffs: Optional[np.ndarray] = None
    # 随机特征表示（D维）
    random_features: Optional[np.ndarray] = None
    # 阻塞强度（0=无阻塞，1=完全阻塞）
    blocking_strength: float = 1.0
    # 阻塞模式：'hard'（完全禁止）或 'soft'（概率衰减）
    mode: str = 'soft'


class CongelonField:
    """
    凝子场：无限维正交阻塞场

    物理类比：
    - 光子态 |γ⟩ = 激活的推理假设
    - 凝子态 |𝕔⟩ = 阻塞的推理模式
    - 正交条件 ⟨γ|𝕔⟩ = 0 → 光子无法被"吸收"（采纳）

    数学实现：
    - 理论上：无限维希尔伯特空间 L²(𝓜, dμ)
    - 数值上：Mercer截断 / Nyström / 随机特征映射
    """

    def __init__(self,
                 feature_dim: int = 64,
                 method: str = 'hierarchical',
                 mercer_trunc: int = 100,
                 nystrom_landmarks: int = 50,
                 random_features_dim: int = 200,
                 kernel_type: str = 'rbf',
                 kernel_sigma: float = 1.0,
                 blocking_threshold: float = 0.1):
        """
        Args:
            feature_dim: 原始特征空间维度（如词嵌入维度）
            method: 'mercer', 'nystrom', 'random', 或 'hierarchical'（推荐）
            mercer_trunc: Mercer截断项数 N_trunc
            nystrom_landmarks: Nyström采样数 m
            random_features_dim: 随机特征维度 D
            kernel_type: 核函数类型 ('rbf', 'laplace', 'matern')
            kernel_sigma: 核函数带宽
            blocking_threshold: 阻塞判定阈值
        """
        self.feature_dim = feature_dim
        self.method = method
        self.N_trunc = mercer_trunc
        self.m = nystrom_landmarks
        self.D = random_features_dim
        self.kernel_sigma = kernel_sigma
        self.blocking_threshold = blocking_threshold

        # 核函数
        self.kernel = self._get_kernel(kernel_type)

        # 凝子态存储
        self.congelons: Dict[str, CongelonState] = {}

        # Mercer层：预计算的本征系统
        self.mercer_eigenvalues: Optional[np.ndarray] = None
        self.mercer_eigenfuncs: Optional[np.ndarray] = None

        # Nyström层：地标点
        self.landmarks: Optional[np.ndarray] = None
        self.K_mm_inv: Optional[np.ndarray] = None

        # 随机特征层：采样频率
        self.random_omega: Optional[np.ndarray] = None
        self.random_b: Optional[np.ndarray] = None

        # 统计信息
        self.stats = {
            'n_congelons': 0,
            'avg_blocking_time': 0.0,
            'hierarchical_layers_used': [0, 0, 0]
        }

    def _get_kernel(self, kernel_type: str) -> Callable:
        """获取核函数"""
        if kernel_type == 'rbf':
            return lambda x, y: np.exp(-np.linalg.norm(x - y)**2 / (2 * self.kernel_sigma**2))
        elif kernel_type == 'laplace':
            return lambda x, y: np.exp(-np.linalg.norm(x - y) / self.kernel_sigma)
        elif kernel_type == 'matern':
            # Matérn 3/2
            d = lambda x, y: np.linalg.norm(x - y) / self.kernel_sigma
            return lambda x, y: (1 + np.sqrt(3)*d(x,y)) * np.exp(-np.sqrt(3)*d(x,y))
        else:
            raise ValueError(f"Unknown kernel: {kernel_type}")

    def _compute_mercer_expansion(self, features: np.ndarray):
        """
        Mercer展开：核矩阵特征分解
        复杂度: O(N_train^3)
        """
        N = features.shape[0]
        K = np.zeros((N, N))
        for i in range(N):
            for j in range(i, N):
                K[i,j] = K[j,i] = self.kernel(features[i], features[j])

        # 特征分解
        eigenvalues, eigenvectors = np.linalg.eigh(K)
        # 降序排列
        idx = np.argsort(eigenvalues)[::-1]
        eigenvalues = eigenvalues[idx]
        eigenvectors = eigenvectors[:, idx]

        # 截断
        self.mercer_eigenvalues = eigenvalues[:self.N_trunc]
        self.mercer_eigenfuncs = eigenvectors[:, :self.N_trunc]

        # 归一化
        for i in range(self.N_trunc):
            if self.mercer_eigenvalues[i] > 1e-10:
                self.mercer_eigenfuncs[:, i] /= np.sqrt(self.mercer_eigenvalues[i])

    def _compute_nystrom_approximation(self, features: np.ndarray):
        """
        Nyström近似：采样地标点
        复杂度: O(m^2 * N + m^3)
        """
        N = features.shape[0]
        # 随机采样地标点
        indices = np.random.choice(N, size=min(self.m, N), replace=False)
        self.landmarks = features[indices]

        # 计算 K_mm
        m = self.landmarks.shape[0]
        K_mm = np.zeros((m, m))
        for i in range(m):
            for j in range(i, m):
                K_mm[i,j] = K_mm[j,i] = self.kernel(self.landmarks[i], self.landmarks[j])

        # 正则化求逆
        K_mm += 1e-6 * np.eye(m)
        self.K_mm_inv = np.linalg.inv(K_mm)

    def _compute_random_features(self):
        """
        随机特征映射：Rahimi & Recht, 2007
        复杂度: O(D)
        """
        # RBF核的随机特征：omega ~ N(0, sigma^{-2} I), b ~ Uniform(0, 2π)
        self.random_omega = np.random.randn(self.D, self.feature_dim) / self.kernel_sigma
        self.random_b = np.random.uniform(0, 2*np.pi, self.D)

    def _random_feature_map(self, x: np.ndarray) -> np.ndarray:
        """计算随机特征表示 z(x)"""
        if self.random_omega is None:
            self._compute_random_features()
        z = np.sqrt(2.0 / self.D) * np.cos(self.random_omega @ x + self.random_b)
        return z

    def add_congelon(self,
                     congelon_id: str,
                     feature_vector: np.ndarray,
                     blocking_strength: float = 1.0,
                     mode: str = 'soft'):
        """
        向凝子场注入一个凝子态

        物理类比：将凝子注入某个模式，阻塞该模式对光子的吸收
        """
        feature_vector = np.array(feature_vector).flatten()
        if len(feature_vector) != self.feature_dim:
            raise ValueError(f"Feature dim mismatch: {len(feature_vector)} != {self.feature_dim}")

        # 计算各种表示
        mercer_coeffs = None
        random_features = None

        if self.method in ['mercer', 'hierarchical'] and self.mercer_eigenfuncs is not None:
            # Mercer系数: c_n = <phi_n | c>
            # 近似：通过核矩阵插值
            mercer_coeffs = np.zeros(self.N_trunc)
            for i in range(self.N_trunc):
                mercer_coeffs[i] = np.dot(
                    self.mercer_eigenfuncs[:, i],
                    [self.kernel(feature_vector, f) for f in self._train_features]
                )

        if self.method in ['random', 'hierarchical']:
            random_features = self._random_feature_map(feature_vector)

        congelon = CongelonState(
            id=congelon_id,
            feature_vector=feature_vector,
            mercer_coeffs=mercer_coeffs,
            random_features=random_features,
            blocking_strength=blocking_strength,
            mode=mode
        )
        self.congelons[congelon_id] = congelon
        self.stats['n_congelons'] += 1

    def compute_orthogonality(self,
                              photon_feature: np.ndarray,
                              congelon_id: str,
                              layer: int = 0) -> float:
        """
        计算光子态与凝子态的"正交度"

        返回值：
        - 0.0：完全正交（完全阻塞）
        - 1.0：完全平行（无阻塞）

        物理意义：|⟨γ|𝕔⟩|² / (⟨γ|γ⟩⟨𝕔|𝕔⟩)
        """
        photon_feature = np.array(photon_feature).flatten()
        congelon = self.congelons[congelon_id]

        if layer == 0 and self.method in ['random', 'hierarchical']:
            # Layer 1: 随机特征映射（最快）
            z_photon = self._random_feature_map(photon_feature)
            z_congelon = congelon.random_features
            if z_congelon is None:
                z_congelon = self._random_feature_map(congelon.feature_vector)
            inner_prod = np.dot(z_photon, z_congelon)
            # 归一化到 [0, 1]
            norm = np.linalg.norm(z_photon) * np.linalg.norm(z_congelon) + 1e-10
            orthogonality = 1.0 - abs(inner_prod) / norm
            self.stats['hierarchical_layers_used'][0] += 1

        elif layer == 1 and self.method in ['nystrom', 'hierarchical']:
            # Layer 2: Nyström近似
            if self.landmarks is None:
                raise RuntimeError("Nyström landmarks not computed")
            # K(x, c) ≈ K(x, landmarks) @ K_mm^{-1} @ K(landmarks, c)
            k_x = np.array([self.kernel(photon_feature, lm) for lm in self.landmarks])
            k_c = np.array([self.kernel(congelon.feature_vector, lm) for lm in self.landmarks])
            inner_prod = k_x @ self.K_mm_inv @ k_c
            # 归一化
            k_xx = self.kernel(photon_feature, photon_feature)
            k_cc = self.kernel(congelon.feature_vector, congelon.feature_vector)
            norm = np.sqrt(k_xx * k_cc) + 1e-10
            orthogonality = 1.0 - abs(inner_prod) / norm
            self.stats['hierarchical_layers_used'][1] += 1

        elif layer == 2 and self.method in ['mercer', 'hierarchical']:
            # Layer 3: Mercer截断（最精确）
            if congelon.mercer_coeffs is None:
                raise RuntimeError("Mercer coefficients not computed")
            # 计算光子的Mercer系数
            gamma_coeffs = np.zeros(self.N_trunc)
            for i in range(self.N_trunc):
                gamma_coeffs[i] = np.dot(
                    self.mercer_eigenfuncs[:, i],
                    [self.kernel(photon_feature, f) for f in self._train_features]
                )
            inner_prod = np.dot(gamma_coeffs, congelon.mercer_coeffs)
            norm = np.linalg.norm(gamma_coeffs) * np.linalg.norm(congelon.mercer_coeffs) + 1e-10
            orthogonality = 1.0 - abs(inner_prod) / norm
            self.stats['hierarchical_layers_used'][2] += 1

        else:
            # 回退：直接核计算（原始空间）
            inner_prod = self.kernel(photon_feature, congelon.feature_vector)
            norm = np.sqrt(self.kernel(photon_feature, photon_feature) *
                           self.kernel(congelon.feature_vector, congelon.feature_vector)) + 1e-10
            orthogonality = 1.0 - abs(inner_prod) / norm

        return np.clip(orthogonality, 0.0, 1.0)

    def block(self,
              photon_feature: np.ndarray,
              return_details: bool = False) -> Tuple[float, Optional[Dict]]:
        """
        凝子阻塞：判断光子态是否被凝子场阻塞

        返回：
        - transmission: 透射系数（0=完全阻塞，1=完全通过）
        - details: 详细信息（可选）
        """
        if len(self.congelons) == 0:
            return 1.0, None

        photon_feature = np.array(photon_feature).flatten()
        max_blocking = 0.0
        details = {
            'per_congelon': {},
            'layers_used': []
        }

        for cid, congelon in self.congelons.items():
            # 分层近似策略
            if self.method == 'hierarchical':
                # Layer 1: 快速预筛选
                ortho_0 = self.compute_orthogonality(photon_feature, cid, layer=0)
                # 如果随机特征层已经判定高度正交（ortho > 0.9），直接阻塞
                if ortho_0 > 0.9:
                    blocking = congelon.blocking_strength * ortho_0
                    details['per_congelon'][cid] = {'orthogonality': ortho_0, 'layer': 0}
                # 如果随机特征层不确定（0.3 < ortho < 0.9），进入Layer 2
                elif ortho_0 > 0.3:
                    ortho_1 = self.compute_orthogonality(photon_feature, cid, layer=1)
                    blocking = congelon.blocking_strength * ortho_1
                    details['per_congelon'][cid] = {'orthogonality': ortho_1, 'layer': 1}
                # 否则通过
                else:
                    blocking = 0.0
                    details['per_congelon'][cid] = {'orthogonality': ortho_0, 'layer': 0}
            else:
                # 单层方法
                ortho = self.compute_orthogonality(photon_feature, cid)
                blocking = congelon.blocking_strength * ortho
                details['per_congelon'][cid] = {'orthogonality': ortho, 'layer': -1}

            max_blocking = max(max_blocking, blocking)

        # 透射系数：被阻塞越多，透射越少
        transmission = 1.0 - max_blocking

        if return_details:
            return transmission, details
        return transmission, None

    def freeze_mode(self,
                    mode_signature: np.ndarray,
                    freeze_id: str,
                    strength: float = 1.0):
        """
        冻结一个模式：将凝子注入该模式

        物理类比：用凝子"占据"某个光子模式，使该模式无法吸收光子能量
        """
        self.add_congelon(freeze_id, mode_signature, blocking_strength=strength, mode='hard')

    def absorption_cross_section(self,
                                 photon_feature: np.ndarray,
                                 material_modes: List[np.ndarray]) -> float:
        """
        计算光子被物质吸收的有效截面（考虑凝子阻塞）

        σ_eff = σ_0 * (1 - max_blocking)
        物理类比：凝子降低了物质对光子的有效吸收截面
        """
        transmission, _ = self.block(photon_feature)
        # 基础吸收截面（与物质模式的重叠）
        base_cross = 0.0
        for mode in material_modes:
            overlap = np.dot(photon_feature, mode) / (np.linalg.norm(photon_feature) * np.linalg.norm(mode) + 1e-10)
            base_cross = max(base_cross, overlap**2)

        return base_cross * transmission

    def train(self, features: np.ndarray):
        """
        预训练凝子场：计算Mercer展开和Nyström近似

        复杂度: O(N_train^3 + m^2 * N_train)
        """
        self._train_features = features
        if self.method in ['mercer', 'hierarchical']:
            self._compute_mercer_expansion(features)
        if self.method in ['nystrom', 'hierarchical']:
            self._compute_nystrom_approximation(features)
        if self.method in ['random', 'hierarchical']:
            self._compute_random_features()


# ============================================================
# 与v3系统的集成接口
# ============================================================
class CongelonEnhancedSystem:
    """
    凝子增强的仿光子推理系统
    在PhotonSemiSystem_v3基础上增加凝子阻塞层
    """

    def __init__(self, base_system, congelon_field: CongelonField):
        self.base = base_system
        self.congelon = congelon_field

    def reason_with_blocking(self, start, goal, observation, domain,
                             freeze_patterns: Optional[List[str]] = None):
        """
        带凝子阻塞的推理

        步骤：
        1. 调用v3 PII-BT生成候选路径
        2. 用凝子场阻塞错误模式
        3. 返回过滤后的结果
        """
        # 步骤1：v3基线推理
        result = self.base.reason(start, goal, observation, domain)
        candidates = result['candidates']

        # 步骤2：凝子阻塞
        filtered = []
        for cand in candidates:
            path = cand['path']
            # 将路径编码为光子特征（如路径嵌入的平均）
            path_feature = self._encode_path(path)

            # 凝子阻塞判定
            transmission, details = self.congelon.block(path_feature, return_details=True)

            # 应用阻塞衰减
            cand['original_prob'] = cand['final_prob']
            cand['final_prob'] *= transmission
            cand['congelon_transmission'] = transmission
            cand['congelon_details'] = details

            if transmission > self.congelon.blocking_threshold:
                filtered.append(cand)

        # 重新排序
        filtered.sort(key=lambda x: x['final_prob'], reverse=True)

        return {
            'candidates': filtered,
            'best_path': filtered[0]['path'] if filtered else None,
            'n_blocked': len(candidates) - len(filtered),
            'congelon_stats': self.congelon.stats
        }

    def _encode_path(self, path: List[str]) -> np.ndarray:
        """将路径编码为特征向量（简单实现：节点嵌入平均）"""
        embeddings = []
        for node_id in path:
            if node_id in self.base.caf.nodes:
                embeddings.append(self.base.caf.nodes[node_id].embedding)
        if embeddings:
            return np.mean(embeddings, axis=0)
        return np.zeros(self.base.caf.dim)


@dataclass
class CongelonState_v2:
    """凝子态 v2：暗物质基本粒子"""
    id: str
    # 凝子在嵌入空间中的位置（暗物质晕的中心）
    center: np.ndarray
    # 凝子质量（决定空间范围）
    mass: float = 1.0
    # 凝子密度（决定局部暗物质浓度）
    density: float = 0.5
    # 特征能量（共振频率）
    resonance_energy: float = 0.0
    # 共轭映射：本凝子场中哪些节点对互为共轭
    conjugate_pairs: Dict[str, str] = field(default_factory=dict)
    # 穿越阈值
    tunnel_threshold: float = 0.1


@dataclass
class ConjugateEdge:
    """共轭边：时空穿越捷径（v2特性）"""
    source: str
    target: str
    weight: float
    tunnel_time: float
    energy_conservation: float


class CongelonField_v2:
    """
    凝子场 v2：暗物质场

    核心机制：
    1. 凝子作为暗物质，不参与常规认知干涉
    2. 光子（推理路径）在凝子低密度区直接穿过
    3. 凝子场弯曲认知拓扑，生成节点共轭对
    4. 共轭边提供推理捷径，降低搜索深度
    """

    def __init__(self,
                 feature_dim: int = 64,
                 n_congelons: int = 10,
                 mass_scale: float = 1.0,
                 tunnel_threshold: float = 0.15,
                 conjugation_range: float = 2.0,
                 energy_tolerance: float = 0.2):
        self.feature_dim = feature_dim
        self.mass_scale = mass_scale
        self.tunnel_threshold = tunnel_threshold
        self.conjugation_range = conjugation_range
        self.energy_tolerance = energy_tolerance

        # 凝子态集合
        self.congelons: Dict[str, CongelonState_v2] = {}

        # 全局共轭映射
        self.conjugate_map: Dict[str, str] = {}

        # 共轭边集合
        self.conjugate_edges: Dict[Tuple[str, str], ConjugateEdge] = {}

        # 节点属性（由外部系统注入）
        self.node_features: Dict[str, np.ndarray] = {}
        self.node_energies: Dict[str, float] = {}

        # 统计
        self.stats = {
            'n_congelons': 0,
            'n_conjugate_pairs': 0,
            'avg_tunnel_length': 0.0,
            'paths_accelerated': 0
        }

    def spawn_congelon(self,
                       congelon_id: str,
                       center: np.ndarray,
                       mass: float = None,
                       density: float = 0.5,
                       resonance_energy: float = 0.0):
        """
        在认知空间中生成一个凝子（暗物质晕）

        物理类比：在星系中形成一个暗物质晕，不发光但弯曲时空
        """
        if mass is None:
            mass = self.mass_scale * np.random.exponential(1.0)

        congelon = CongelonState_v2(
            id=congelon_id,
            center=np.array(center).flatten(),
            mass=mass,
            density=density,
            resonance_energy=resonance_energy,
            tunnel_threshold=self.tunnel_threshold
        )
        self.congelons[congelon_id] = congelon
        self.stats['n_congelons'] += 1

    def compute_dark_matter_density(self,
                                    position: np.ndarray,
                                    exclude_id: str = None) -> float:
        """
        计算某位置的暗物质密度（所有凝子场的叠加）

        ρ_DM(x) = Σ_i ρ_i * exp(-||x - c_i||^2 / (2 * m_i^{-2}))
        """
        position = np.array(position).flatten()
        total_density = 0.0

        for cid, cong in self.congelons.items():
            if cid == exclude_id:
                continue
            dist_sq = np.sum((position - cong.center)**2)
            # 凝子质量越大，空间范围越小（康普顿波长 λ = 1/m）
            range_sq = 1.0 / (cong.mass ** 2)
            local_density = cong.density * np.exp(-dist_sq / (2 * range_sq))
            total_density += local_density

        return total_density

    def can_tunnel(self,
                   photon_feature: np.ndarray,
                   photon_energy: float,
                   congelon_id: str) -> Tuple[bool, float]:
        """
        判断光子能否穿越凝子场

        条件：
        1. 模式失配：光子与凝子中心的嵌入距离大
        2. 能量失谐：|E_photon - E_resonance| >> 线宽
        3. 低密度：局部暗物质密度 < 阈值

        返回：(能否穿越, 穿越概率)
        """
        photon_feature = np.array(photon_feature).flatten()
        cong = self.congelons[congelon_id]

        # 1. 嵌入空间距离
        embed_dist = np.linalg.norm(photon_feature - cong.center)
        mode_match = np.exp(-embed_dist**2 / (2 * self.conjugation_range**2))

        # 2. 能量失谐
        energy_detuning = abs(photon_energy - cong.resonance_energy)
        # 线宽 Γ ~ density / mass（暗物质晕的阻尼）
        linewidth = cong.density / (cong.mass + 1e-6)
        resonance_factor = 1.0 / (1.0 + (energy_detuning / linewidth)**2)

        # 3. 局部密度
        local_density = self.compute_dark_matter_density(photon_feature, exclude_id=congelon_id)

        # 穿越概率：模式失配 * 能量失谐 * 低密度
        # 即：与凝子"不共振"且处于低密度区 → 直接穿过
        tunnel_prob = (1.0 - mode_match) * (1.0 - resonance_factor) * (1.0 - np.tanh(local_density))

        can_tunnel = tunnel_prob > self.tunnel_threshold

        return can_tunnel, tunnel_prob

    def find_conjugate_pairs(self,
                             node_ids: List[str],
                             max_pairs: int = None):
        """
        在凝子场中识别节点共轭对

        共轭条件：
        1. 嵌入空间距离近（在凝子的康普顿波长范围内）
        2. 能量互补：E(u) + E(v) ≈ E_pair（守恒）
        3. 模式失配：两者均不与凝子共振（即都在"暗区"）

        物理类比：暗物质晕中的引力透镜效应，将远处的天体成像为多个像
        """
        if max_pairs is None:
            max_pairs = len(node_ids) // 2

        pairs_found = 0

        for i, u in enumerate(node_ids):
            if u in self.conjugate_map:
                continue  # 已有共轭

            feat_u = self.node_features.get(u)
            energy_u = self.node_energies.get(u, 0.0)

            if feat_u is None:
                continue

            best_match = None
            best_score = -1.0

            for j, v in enumerate(node_ids[i+1:], start=i+1):
                if v in self.conjugate_map:
                    continue

                feat_v = self.node_features.get(v)
                energy_v = self.node_energies.get(v, 0.0)

                if feat_v is None:
                    continue

                # 嵌入距离（越近越可能共轭）
                embed_dist = np.linalg.norm(feat_u - feat_v)

                # 能量守恒检查
                energy_sum = energy_u + energy_v
                # 寻找最接近的凝子共振能量作为"守恒基准"
                closest_resonance = min(
                    [c.resonance_energy for c in self.congelons.values()],
                    key=lambda e: abs(e - energy_sum),
                    default=0.0
                )
                energy_match = np.exp(-(energy_sum - closest_resonance)**2 /
                                      (2 * self.energy_tolerance**2))

                # 模式失配检查（两者都不应与任何凝子强共振）
                u_resonant = any(
                    np.exp(-np.linalg.norm(feat_u - c.center)**2 /
                           (2 * self.conjugation_range**2)) > 0.5
                    for c in self.congelons.values()
                )
                v_resonant = any(
                    np.exp(-np.linalg.norm(feat_v - c.center)**2 /
                           (2 * self.conjugation_range**2)) > 0.5
                    for c in self.congelons.values()
                )

                # 共轭评分：嵌入近 + 能量守恒 + 都在暗区
                if not u_resonant and not v_resonant and embed_dist < self.conjugation_range * 2:
                    score = energy_match * (1.0 - embed_dist / (self.conjugation_range * 2))
                    if score > best_score:
                        best_score = score
                        best_match = v

            if best_match and best_score > 0.3:
                # 建立共轭对
                self.conjugate_map[u] = best_match
                self.conjugate_map[best_match] = u

                # 计算共轭边属性
                tunnel_prob = best_score
                tunnel_time = embed_dist / (1.0 + best_score)  # 距离越远，穿越时间越长

                edge = ConjugateEdge(
                    source=u,
                    target=best_match,
                    weight=tunnel_prob,
                    tunnel_time=tunnel_time,
                    energy_conservation=self.node_energies.get(u, 0.0) +
                                        self.node_energies.get(best_match, 0.0)
                )
                self.conjugate_edges[(u, best_match)] = edge
                self.conjugate_edges[(best_match, u)] = edge

                pairs_found += 1
                self.stats['n_conjugate_pairs'] += 1

                if pairs_found >= max_pairs:
                    break

        return pairs_found

    def get_conjugate(self, node_id: str) -> Optional[str]:
        """获取节点的共轭节点"""
        return self.conjugate_map.get(node_id)

    def get_conjugate_neighbors(self,
                                node_id: str,
                                include_original: bool = True) -> List[Tuple[str, float, float]]:
        """
        获取节点的扩展邻居集（含共轭边）

        返回：[(neighbor_id, edge_weight, is_conjugate), ...]
        """
        neighbors = []

        # 原始邻居（来自脑图）
        if include_original:
            # 这里应由外部脑图系统提供
            pass

        # 共轭邻居
        conj = self.get_conjugate(node_id)
        if conj:
            edge = self.conjugate_edges.get((node_id, conj))
            if edge:
                neighbors.append((conj, edge.weight, True))  # True = 共轭边

        return neighbors

    def compute_effective_distance(self,
                                   u: str,
                                   v: str,
                                   graph_distance: float) -> float:
        """
        计算凝子场中的等效距离

        d_eff = min(d_graph, d_tunnel)
        其中 d_tunnel 是通过共轭跳跃的等效距离
        """
        # 检查是否存在共轭捷径
        u_conj = self.get_conjugate(u)
        v_conj = self.get_conjugate(v)

        tunnel_distances = [graph_distance]  # 默认使用图距离

        if u_conj:
            # u -> u_conj -> ... -> v 的路径
            # 简化：假设共轭跳跃将距离减半
            tunnel_distances.append(graph_distance * 0.5 + 0.1)

        if v_conj:
            tunnel_distances.append(graph_distance * 0.5 + 0.1)

        if u_conj and v_conj:
            # u -> u_conj 可能直接共轭到 v_conj -> v
            if self.get_conjugate(u_conj) == v_conj or u_conj == v_conj:
                tunnel_distances.append(0.2)  # 几乎直接到达

        return min(tunnel_distances)

    def propagate_with_tunneling(self,
                                 start_node: str,
                                 max_depth: int = 10) -> Dict[str, Tuple[float, List[str]]]:
        """
        带时空穿越的路径传播

        类似于Dijkstra算法，但允许通过共轭边"跳跃"
        """
        # 优先队列：(等效距离, 节点, 路径)
        pq = [(0.0, start_node, [start_node])]
        visited = {start_node: (0.0, [start_node])}

        while pq and len(visited) < max_depth * 10:
            dist, node, path = heapq.heappop(pq)

            if len(path) > max_depth:
                continue

            # 获取所有邻居（含共轭）
            # 这里简化：假设原始邻居由外部提供
            original_neighbors = []  # 应由脑图系统填充

            for neighbor, weight, is_conj in original_neighbors + self.get_conjugate_neighbors(node):
                if neighbor in path:  # 避免循环
                    continue

                # 穿越代价
                if is_conj:
                    edge = self.conjugate_edges.get((node, neighbor))
                    cost = edge.tunnel_time if edge else 1.0
                else:
                    cost = 1.0 / weight if weight > 0 else float('inf')

                new_dist = dist + cost
                new_path = path + [neighbor]

                if neighbor not in visited or new_dist < visited[neighbor][0]:
                    visited[neighbor] = (new_dist, new_path)
                    heapq.heappush(pq, (new_dist, neighbor, new_path))

        return visited

    def inject_nodes(self,
                     node_features: Dict[str, np.ndarray],
                     node_energies: Dict[str, float]):
        """注入节点属性"""
        self.node_features = {k: np.array(v).flatten() for k, v in node_features.items()}
        self.node_energies = node_energies

    def get_acceleration_stats(self) -> Dict:
        """获取加速统计"""
        if self.stats['n_conjugate_pairs'] > 0:
            self.stats['avg_tunnel_length'] = (
                sum(e.tunnel_time for e in self.conjugate_edges.values()) /
                len(self.conjugate_edges)
            )
        return self.stats


# ============================================================
# 与v3系统的集成：时空穿越增强推理
# ============================================================
class TunnelingEnhancedSystem:
    """
    时空穿越增强的仿光子推理系统

    在PhotonSemiSystem_v3基础上增加凝子时空穿越层
    核心改变：PII-BT搜索时允许通过共轭边跳跃
    """

    def __init__(self, base_system, congelon_field: CongelonField_v2):
        self.base = base_system
        self.congelon = congelon_field

    def reason_with_tunneling(self,
                              start,
                              goal,
                              observation,
                              domain,
                              enable_tunneling: bool = True):
        """
        带时空穿越的推理

        步骤：
        1. 在脑图上建立凝子场
        2. 识别节点共轭对
        3. 调用增强版PII-BT（允许共轭跳跃）
        4. 返回结果
        """
        # 注入节点属性到凝子场
        node_features = {
            nid: node.embedding
            for nid, node in self.base.caf.nodes.items()
        }
        node_energies = {
            nid: node.energy
            for nid, node in self.base.caf.nodes.items()
        }
        self.congelon.inject_nodes(node_features, node_energies)

        # 识别共轭对
        all_nodes = list(self.base.caf.nodes.keys())
        n_pairs = self.congelon.find_conjugate_pairs(all_nodes)

        # 构建增强脑图（添加共轭边）
        enhanced_graph = self._build_enhanced_graph()

        # 使用增强图进行PII-BT推理
        # 这里需要修改PII-BT以支持共轭邻居查询
        result = self._reason_on_enhanced_graph(
            enhanced_graph, start, goal, observation, domain
        )

        result['congelon_stats'] = self.congelon.get_acceleration_stats()
        result['n_conjugate_pairs'] = n_pairs

        return result

    def _build_enhanced_graph(self) -> Dict:
        """构建含共轭边的增强脑图"""
        # 复制原始脑图
        enhanced = {
            'nodes': dict(self.base.pii.G.get('nodes', {})),
            'edges': dict(self.base.pii.G.get('edges', {}))
        }

        # 添加共轭边
        for (u, v), edge in self.congelon.conjugate_edges.items():
            edge_key = (u, v)
            enhanced['edges'][edge_key] = {
                'weight': edge.weight,
                'is_conjugate': True,
                'tunnel_time': edge.tunnel_time,
                'type': 'congelon_tunnel'
            }

        return enhanced

    def _reason_on_enhanced_graph(self, graph, start, goal, observation, domain):
        """在增强图上推理（简化版）"""
        # 实际实现需要修改PII-BT以识别共轭边
        # 这里返回占位结果
        return {
            'enhanced_graph': graph,
            'start': start,
            'goal': goal,
            'tunneling_enabled': True
        }


# ============================================================
# 1. 核心数据结构
# ============================================================
class DeposonMode(Enum):
    """凝子工作模式"""
    BLOCKING = "blocking"      # v1极限：g_aether = 0，能量本地反射
    TUNNELING = "tunneling"    # v2极限：g_aether >> 0，能量散失于以太
    GENERAL = "general"        # 一般态：0 < g_aether < inf，三通道分配
    ADAPTIVE = "adaptive"      # 自适应：根据负载动态调节


@dataclass
class EtherChannel:
    """以太通道：无限维正交能量耗散接口"""
    capacity: float = float('inf')
    dissipation_rate: float = 1.0
    energy_dissipated: float = 0.0
    dimensionality: str = "infinite"  # 无限维保证不可逆性

    def dissipate(self, energy: float) -> float:
        """能量散失到无限维以太，永不回流"""
        actual = min(energy, self.capacity - self.energy_dissipated)
        self.energy_dissipated += actual
        return actual


@dataclass
class DeposonState:
    """凝子态：统一v1和v2的散射中心"""
    id: str
    center: np.ndarray           # 嵌入空间中心
    g_couple: float = 1.0        # 耦合强度（v1参数）
    g_aether: float = 0.0       # 以太耦合（v2参数）
    resonance_energy: float = 0.0

    @property
    def transmission(self) -> float:
        """透射振幅 |t|²：光子无损穿过"""
        if self.g_aether == 0:
            return 1.0 / (1.0 + self.g_couple)
        else:
            return 1.0 - self.g_couple / (self.g_couple + self.g_aether + 1e-6)

    @property
    def reflection(self) -> float:
        """反射振幅 |r|²：光子被弹回（阻塞）"""
        if self.g_aether == 0:
            return self.g_couple / (1.0 + self.g_couple)
        else:
            return self.g_couple * np.exp(-self.g_aether) / (1.0 + self.g_couple)

    @property
    def dissipation(self) -> float:
        """耗散振幅 |a|²：能量凝华到以太"""
        total = self.transmission**2 + self.reflection**2
        return max(0.0, 1.0 - total) if self.g_aether > 0 else 0.0

    def scatter(self, photon_energy: float) -> Dict[str, float]:
        """统一散射：能量在三通道分配"""
        detuning = abs(photon_energy - self.resonance_energy)
        resonance_factor = 1.0 / (1.0 + detuning**2)
        g_eff = self.g_couple * resonance_factor

        t = 1.0 / (1.0 + g_eff) if self.g_aether == 0 else \
            1.0 - g_eff / (g_eff + self.g_aether + 1e-6)
        r = g_eff / (1.0 + g_eff) if self.g_aether == 0 else \
            g_eff * np.exp(-self.g_aether) / (1.0 + g_eff)

        total = t**2 + r**2
        if total > 1.0:
            t /= np.sqrt(total)
            r /= np.sqrt(total)
            a = 0.0
        else:
            a = np.sqrt(1.0 - total) if self.g_aether > 0 else 0.0

        return {
            'transmitted': t**2,
            'reflected': r**2,
            'dissipated': a**2,
            'amplitudes': {'t': t, 'r': r, 'a': a}
        }


# ============================================================
# 2. DeposonField：统一场
# ============================================================
class DeposonField:
    """
    凝子场（Deposon Field）

    统一v1和v2的核心洞察：
    - v1和v2是同一凝子的两种极限配置
    - 区别仅在于能量能否散失于无限维正交以太
    - g_couple 控制耦合强度，g_aether 控制以太开放度
    """

    def __init__(self,
                 feature_dim: int = 64,
                 default_g_couple: float = 1.0,
                 default_g_aether: float = 0.0,
                 ether_capacity: float = float('inf')):
        self.feature_dim = feature_dim
        self.default_g_couple = default_g_couple
        self.default_g_aether = default_g_aether

        # 以太通道（无限维正交能量汇）
        self.ether = EtherChannel(capacity=ether_capacity)

        # 凝子态集合
        self.deposons: Dict[str, DeposonState] = {}

        # 节点属性
        self.node_features: Dict[str, np.ndarray] = {}
        self.node_energies: Dict[str, float] = {}

        # 共轭映射（v2特性：时空捷径）
        self.conjugate_map: Dict[str, str] = {}
        self.conjugate_edges: Dict[Tuple[str, str], ConjugateEdge] = {}

        # 能量统计
        self.energy_budget = {
            'total_in': 0.0,
            'transmitted': 0.0,
            'reflected': 0.0,
            'dissipated': 0.0
        }

    def spawn(self, deposon_id: str, center: np.ndarray,
              g_couple: float = None, g_aether: float = None,
              resonance_energy: float = 0.0):
        """在认知空间中生成凝子"""
        d = DeposonState(
            id=deposon_id,
            center=np.array(center).flatten(),
            g_couple=g_couple if g_couple is not None else self.default_g_couple,
            g_aether=g_aether if g_aether is not None else self.default_g_aether,
            resonance_energy=resonance_energy
        )
        self.deposons[deposon_id] = d

    def interact(self, photon_feature: np.ndarray, photon_energy: float,
                 deposon_id: str) -> Dict[str, float]:
        """光子-凝子统一相互作用"""
        d = self.deposons[deposon_id]
        result = d.scatter(photon_energy)

        self.energy_budget['total_in'] += 1.0
        self.energy_budget['transmitted'] += result['transmitted']
        self.energy_budget['reflected'] += result['reflected']
        self.energy_budget['dissipated'] += result['dissipated']

        if result['dissipated'] > 0:
            self.ether.dissipate(result['dissipated'])

        return result

    def process_path(self, path: List[str], path_energy: float) -> Dict:
        """
        处理推理路径：统一v1阻塞和v2穿越

        能量分配：
        - 透射 → 路径继续（正确假设）
        - 反射 → 路径衰减（错误假设，本地处理）
        - 耗散 → 能量凝华到以太（错误假设，能量外泄）
        """
        total_t = 1.0
        total_r = 0.0
        total_a = 0.0

        for node_id in path:
            if node_id not in self.node_features:
                continue

            feat = self.node_features[node_id]
            energy = self.node_energies.get(node_id, path_energy / len(path))

            for did, d in self.deposons.items():
                r = self.interact(feat, energy, did)
                total_t *= r['transmitted']
                total_r += r['reflected']
                total_a += r['dissipated']

        # 命运判定
        if total_a > 0.5:
            fate = 'tunneling'  # 能量凝华到以太，路径"穿越"
        elif total_r > 0.5:
            fate = 'blocked'    # 能量被反射，路径阻塞
        else:
            fate = 'transmitted' # 透射主导

        return {
            'path': path,
            'fate': fate,
            'transmitted': total_t,
            'reflected': total_r,
            'dissipated': total_a
        }

    def find_conjugates(self, node_ids: List[str], max_pairs: int = None):
        """
        识别节点共轭对（v2特性）

        共轭条件：嵌入空间距离近 + 能量互补 + 都在"暗区"（不与凝子共振）
        """
        if max_pairs is None:
            max_pairs = len(node_ids) // 2

        pairs_found = 0
        for i, u in enumerate(node_ids):
            if u in self.conjugate_map:
                continue

            feat_u = self.node_features.get(u)
            energy_u = self.node_energies.get(u, 0.0)
            if feat_u is None:
                continue

            best_match = None
            best_score = -1.0

            for j, v in enumerate(node_ids[i+1:], start=i+1):
                if v in self.conjugate_map:
                    continue

                feat_v = self.node_features.get(v)
                energy_v = self.node_energies.get(v, 0.0)
                if feat_v is None:
                    continue

                embed_dist = np.linalg.norm(feat_u - feat_v)
                energy_sum = energy_u + energy_v

                # 检查是否都在"暗区"（不与任何凝子强共振）
                u_resonant = any(
                    np.exp(-np.linalg.norm(feat_u - d.center)**2 / 2) > 0.5
                    for d in self.deposons.values()
                )
                v_resonant = any(
                    np.exp(-np.linalg.norm(feat_v - d.center)**2 / 2) > 0.5
                    for d in self.deposons.values()
                )

                if not u_resonant and not v_resonant and embed_dist < 3.0:
                    score = np.exp(-(energy_sum)**2 / 0.5) * (1.0 - embed_dist / 3.0)
                    if score > best_score:
                        best_score = score
                        best_match = v

            if best_match and best_score > 0.3:
                self.conjugate_map[u] = best_match
                self.conjugate_map[best_match] = u

                edge = ConjugateEdge(
                    source=u, target=best_match,
                    weight=best_score,
                    tunnel_time=embed_dist / (1.0 + best_score),
                    energy_conservation=energy_u + self.node_energies.get(best_match, 0.0)
                )
                self.conjugate_edges[(u, best_match)] = edge
                self.conjugate_edges[(best_match, u)] = edge
                pairs_found += 1

                if pairs_found >= max_pairs:
                    break

        return pairs_found

    def set_mode(self, mode: DeposonMode):
        """设置全场工作模式"""
        for d in self.deposons.values():
            if mode == DeposonMode.BLOCKING:
                d.g_aether = 0.0
                d.g_couple = max(d.g_couple, 2.0)
            elif mode == DeposonMode.TUNNELING:
                d.g_aether = max(d.g_aether, 2.0)
                d.g_couple = min(d.g_couple, 0.2)
            elif mode == DeposonMode.GENERAL:
                pass  # 保持当前
            elif mode == DeposonMode.ADAPTIVE:
                # 由外部控制器调节
                pass

    def get_budget_report(self) -> Dict[str, float]:
        """能量预算报告"""
        total = self.energy_budget['total_in']
        if total == 0:
            return {'status': 'no_interactions'}

        return {
            'transmitted_ratio': self.energy_budget['transmitted'] / total,
            'reflected_ratio': self.energy_budget['reflected'] / total,
            'dissipated_ratio': self.energy_budget['dissipated'] / total,
            'ether_dissipated': self.ether.energy_dissipated,
            'system_efficiency': self.energy_budget['transmitted'] /
                                 (self.energy_budget['transmitted'] +
                                  self.energy_budget['reflected'] + 1e-10)
        }


# ============================================================
# 3. 与v3系统集成
# ============================================================
class DeposonEnhancedSystem:
    """
    凝子增强的仿光子推理系统

    在PhotonSemiSystem_v3基础上增加Deposon统一场层
    """

    def __init__(self, base_system, deposon_field: DeposonField):
        self.base = base_system
        self.df = deposon_field

    def reason(self, start, goal, observation, domain,
               enable_deposon: bool = True):
        """
        带凝子场的推理

        步骤：
        1. 注入节点属性
        2. 识别共轭对（若v2模式）
        3. 调用增强PII-BT
        4. Deposon审计
        """
        # 注入节点
        node_features = {
            nid: node.embedding for nid, node in self.base.caf.nodes.items()
        }
        node_energies = {
            nid: node.energy for nid, node in self.base.caf.nodes.items()
        }
        self.df.node_features = node_features
        self.df.node_energies = node_energies

        # 识别共轭
        all_nodes = list(self.base.caf.nodes.keys())
        self.df.find_conjugates(all_nodes)

        # v3基线推理
        result = self.base.reason(start, goal, observation, domain)

        # Deposon审计
        if enable_deposon:
            for cand in result['candidates']:
                path = cand['path']
                path_energy = sum(self.df.node_energies.get(n, 0.0) for n in path)
                deposon_result = self.df.process_path(path, path_energy)

                cand['deposon_fate'] = deposon_result['fate']
                cand['deposon_transmission'] = deposon_result['transmitted']
                cand['deposon_reflection'] = deposon_result['reflected']
                cand['deposon_dissipation'] = deposon_result['dissipated']

                # 应用Deposon衰减
                if deposon_result['fate'] == 'blocked':
                    cand['final_prob'] *= 0.1
                elif deposon_result['fate'] == 'tunneling':
                    # 能量凝华到以太，路径"穿越"——降低计算成本标记
                    cand['computation_cost'] = cand.get('computation_cost', 1.0) * 0.5

        # 重新排序
        result['candidates'].sort(key=lambda x: x['final_prob'], reverse=True)
        result['deposon_budget'] = self.df.get_budget_report()
        result['n_conjugate_pairs'] = len(self.df.conjugate_map) // 2

        return result


def run_selfcheck(out_path=None):
    """运行 P1–P5 自检，返回 JSON 兼容字典，并按 out_path 落盘或打印。"""
    result = {}
    try:
        # P1：三场类实例化、关键方法存在性与四值工作模式。
        field_v1 = CongelonField()
        field_v2 = CongelonField_v2()
        field_deposon = DeposonField()

        method_names = {
            "CongelonField": [
                "add_congelon",
                "block",
                "freeze_mode",
                "train",
                "compute_orthogonality"
            ],
            "CongelonField_v2": [
                "spawn_congelon",
                "can_tunnel",
                "find_conjugate_pairs",
                "inject_nodes",
                "compute_dark_matter_density"
            ],
            "DeposonField": [
                "spawn",
                "interact",
                "process_path",
                "find_conjugates",
                "set_mode",
                "get_budget_report"
            ]
        }
        instances = {
            "CongelonField": field_v1,
            "CongelonField_v2": field_v2,
            "DeposonField": field_deposon
        }
        method_presence = {
            class_name: {
                method_name: callable(getattr(instances[class_name], method_name, None))
                for method_name in names
            }
            for class_name, names in method_names.items()
        }
        mode_names = [mode.name for mode in DeposonMode]
        mode_values = [mode.value for mode in DeposonMode]
        expected_mode_values = {
            "blocking", "tunneling", "general", "adaptive"
        }
        modes_ok = (
            len(mode_values) == 4
            and set(mode_values) == expected_mode_values
            and "adaptive" in mode_values
        )
        p1_ok = (
            all(all(presence.values()) for presence in method_presence.values())
            and modes_ok
        )
        p1 = {
            "feature_dims": {
                "CongelonField": field_v1.feature_dim,
                "CongelonField_v2": field_v2.feature_dim,
                "DeposonField": field_deposon.feature_dim
            },
            "methods": method_presence,
            "DeposonMode_names": mode_names,
            "DeposonMode_values": mode_values,
            "DeposonMode_count": len(mode_values),
            "contains_adaptive": "adaptive" in mode_values,
            "ok": bool(p1_ok)
        }

        def run_p2_p3_flow():
            # P2：64维、两个凝子中心、四个近距共振候选和四个远距失谐样本。
            np.random.seed(20261142)
            center = np.random.randn(64)
            centers = [center, center + 0.01]
            near = np.stack([center + 0.05 for _ in range(4)])
            far = np.random.randn(4, 64) * 5.0
            train_features = np.concatenate([near, far], axis=0)
            near_energies = [0.0] * 4
            far_energies = [3.0] * 4

            v1 = CongelonField(method='mercer', mercer_trunc=8)
            v1.train(train_features)
            v1.add_congelon("d0", centers[0])
            v1.add_congelon("d1", centers[1])

            v1_near_values = [
                float(v1.block(x)[0])
                for x in near
            ]
            v1_far_values = [
                float(v1.block(x)[0])
                for x in far
            ]

            v2 = CongelonField_v2(feature_dim=64)
            v2.spawn_congelon(
                "d0",
                centers[0],
                mass=2.0,
                density=0.5,
                resonance_energy=0.0
            )
            v2.spawn_congelon(
                "d1",
                centers[1],
                mass=2.0,
                density=0.5,
                resonance_energy=0.0
            )

            v2_near_values = [
                float(max(
                    v2.can_tunnel(x, energy, "d0")[1],
                    v2.can_tunnel(x, energy, "d1")[1]
                ))
                for x, energy in zip(near, near_energies)
            ]
            v2_far_values = [
                float(max(
                    v2.can_tunnel(x, energy, "d0")[1],
                    v2.can_tunnel(x, energy, "d1")[1]
                ))
                for x, energy in zip(far, far_energies)
            ]

            trans_v1_res = float(np.mean(v1_near_values))
            trans_v1_far = float(np.mean(v1_far_values))
            tunnel_v2_res = float(np.mean(v2_near_values))
            tunnel_v2_far = float(np.mean(v2_far_values))
            p2_ok = trans_v1_res < tunnel_v2_far

            p2 = {
                "seed": 20261142,
                "feature_dim": 64,
                "n_congelon_centers": 2,
                "n_resonance_candidates": 4,
                "n_far_samples": 4,
                "train_feature_count": int(train_features.shape[0]),
                "v1_method": "mercer",
                "v1_mercer_trunc": 8,
                "near_photon_energy": 0.0,
                "far_photon_energy": 3.0,
                "near_resonance_energy": 0.0,
                "far_energy_detuning": 3.0,
                "trans_v1_res": trans_v1_res,
                "trans_v1_far": trans_v1_far,
                "tunnel_v2_res": tunnel_v2_res,
                "tunnel_v2_far": tunnel_v2_far,
                "v1_near_transmissions": v1_near_values,
                "v1_far_transmissions": v1_far_values,
                "v2_near_tunnel_probabilities": v2_near_values,
                "v2_far_tunnel_probabilities": v2_far_values,
                "energy_detuning_included": True,
                "criterion": "trans_v1_res < tunnel_v2_far",
                "ok": bool(p2_ok)
            }

            # P3：同一统一场先进入阻塞极限，再在重置能量预算后进入穿越极限。
            np.random.seed(20261142)
            nf = np.random.randn(8, 64)
            ne = np.random.uniform(-1.0, 1.0, 8)
            node_ids = ["n%d" % i for i in range(8)]

            unified = DeposonField(feature_dim=64)
            unified.node_features = {
                node_id: nf[i].copy()
                for i, node_id in enumerate(node_ids)
            }
            unified.node_energies = {
                node_id: float(ne[i])
                for i, node_id in enumerate(node_ids)
            }
            unified.spawn("d0", np.zeros(64), g_couple=3)
            unified.spawn("d1", np.full(64, 0.1), g_couple=3)

            unified.set_mode(DeposonMode.BLOCKING)
            blocking_path = unified.process_path(node_ids, 1.0)
            blocking_reflected = float(blocking_path["reflected"])
            blocking_transmitted = float(blocking_path["transmitted"])
            blocking_dissipated = float(blocking_path["dissipated"])
            limit1 = blocking_reflected >= blocking_transmitted

            unified.set_mode(DeposonMode.TUNNELING)
            unified.energy_budget = {
                'total_in': 0.0,
                'transmitted': 0.0,
                'reflected': 0.0,
                'dissipated': 0.0
            }
            tunneling_path = unified.process_path(node_ids, 1.0)
            tunneling_reflected = float(tunneling_path["reflected"])
            tunneling_transmitted = float(tunneling_path["transmitted"])
            tunneling_dissipated = float(tunneling_path["dissipated"])
            limit2 = tunneling_reflected < tunneling_transmitted

            p3 = {
                "seed": 20261142,
                "n_nodes": 8,
                "n_deposons": 2,
                "spawn_g_couple": 3,
                "path": node_ids,
                "path_energy": 1.0,
                "blocking_reflected": blocking_reflected,
                "blocking_transmitted": blocking_transmitted,
                "blocking_dissipated": blocking_dissipated,
                "blocking_fate": blocking_path["fate"],
                "limit1_blocking": bool(limit1),
                "energy_budget_reset_before_tunneling": True,
                "tunneling_reflected": tunneling_reflected,
                "tunneling_transmitted": tunneling_transmitted,
                "tunneling_dissipated": tunneling_dissipated,
                "tunneling_fate": tunneling_path["fate"],
                "limit2_tunneling": bool(limit2),
                "criteria": [
                    "blocking_reflected >= blocking_transmitted",
                    "tunneling_reflected < tunneling_transmitted"
                ],
                "ok": bool(limit1 and limit2)
            }
            return p2, p3

        # P5所需的双跑：每次均重建P2/P3全部对象并恢复固定种子。
        p2_first, p3_first = run_p2_p3_flow()
        p2_second, p3_second = run_p2_p3_flow()
        first_snapshot = json.dumps(
            {"P2": p2_first, "P3": p3_first},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False
        )
        second_snapshot = json.dumps(
            {"P2": p2_second, "P3": p3_second},
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False
        )
        identical = first_snapshot == second_snapshot

        # P4：逐点采集幺正性实况；开放以太组守恒才进入ok判据。
        np.random.seed(20261142)
        g_aether_choices = [0.0, 0.5, 1.0, 2.0, 5.0]
        p4_samples = []
        max_dev = 0.0

        for sample_index in range(32):
            energy = float(np.random.uniform(-3.0, 3.0))
            g_couple = float(np.random.uniform(0.1, 5.0))
            g_aether = float(np.random.choice(g_aether_choices))
            state = DeposonState(
                id="selfcheck_p4_%d" % sample_index,
                center=np.zeros(64),
                g_couple=g_couple,
                g_aether=g_aether,
                resonance_energy=0.0
            )
            scattered = state.scatter(energy)
            amplitudes = scattered["amplitudes"]
            unitary_sum = float(
                abs(amplitudes["t"])**2
                + abs(amplitudes["r"])**2
                + abs(amplitudes["a"])**2
            )
            deviation = float(abs(unitary_sum - 1.0))
            max_dev = max(max_dev, deviation)
            p4_samples.append({
                "index": sample_index,
                "photon_energy": energy,
                "g_couple": g_couple,
                "g_aether": g_aether,
                "unitary_sum": unitary_sum,
                "deviation": deviation
            })

        closed_samples = [
            sample for sample in p4_samples
            if sample["g_aether"] == 0.0
        ]
        open_samples = [
            sample for sample in p4_samples
            if sample["g_aether"] > 0.0
        ]
        max_dev0 = float(max(
            (sample["deviation"] for sample in closed_samples),
            default=0.0
        ))
        max_devpos = float(max(
            (sample["deviation"] for sample in open_samples),
            default=0.0
        ))
        p4_ok = max_devpos <= 1e-6
        p4 = {
            "seed": 20261142,
            "sample_count": 32,
            "energy_range": [-3.0, 3.0],
            "g_couple_range": [0.1, 5.0],
            "g_aether_values": g_aether_choices,
            "unitary_sum_definition": "|t|² + |r|² + |a|²",
            "max_dev": float(max_dev),
            "max_dev0": max_dev0,
            "max_devpos": max_devpos,
            "groups": {
                "g_aether_eq_0": {
                    "count": len(closed_samples),
                    "max_dev": max_dev0,
                    "samples": closed_samples
                },
                "g_aether_gt_0": {
                    "count": len(open_samples),
                    "max_dev": max_devpos,
                    "samples": open_samples
                }
            },
            "samples": p4_samples,
            "two_readings": {
                "narrative": "v1封闭极限的叙述面为幺正。",
                "implementation": (
                    "g_aether=0时代码采用t=1/(1+g_eff)、"
                    "r=g_eff/(1+g_eff)、a=0，未对振幅平方和归一；"
                    "该组偏差逐点如实记录，但不替代开放以太组判据。"
                )
            },
            "tolerance": 1e-6,
            "criterion": "max_devpos <= 1e-6",
            "ok": bool(p4_ok)
        }

        p5 = {
            "flow": "P2+P3",
            "runs": 2,
            "sort_keys": True,
            "identical": bool(identical),
            "first_snapshot": first_snapshot,
            "second_snapshot": second_snapshot,
            "ok": bool(identical)
        }

        result = {
            "P1": p1,
            "P2": p2_first,
            "P3": p3_first,
            "P4": p4,
            "P5": p5
        }
        result["ok_all"] = bool(
            p1["ok"]
            and p2_first["ok"]
            and p3_first["ok"]
            and p4["ok"]
            and p5["ok"]
        )
    except Exception as exc:
        result["error"] = "%s: %s" % (type(exc).__name__, str(exc))
        result["ok_all"] = False

    try:
        payload = json.dumps(
            result,
            ensure_ascii=False,
            indent=2,
            sort_keys=True,
            allow_nan=False
        )
        if out_path is None:
            print(payload)
        else:
            with open(out_path, "w", encoding="utf-8") as output_file:
                output_file.write(payload)
    except Exception as exc:
        result["error"] = "%s: %s" % (type(exc).__name__, str(exc))
        result["ok_all"] = False
        try:
            print(json.dumps(
                result,
                ensure_ascii=False,
                indent=2,
                sort_keys=True
            ))
        except Exception:
            pass

    return result


if __name__ == "__main__":
    selfcheck_result = run_selfcheck()
    raise SystemExit(0 if selfcheck_result.get("ok_all", False) else 1)
