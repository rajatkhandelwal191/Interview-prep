# --- 1. SUPERVISED LEARNING ---
# Kyun: Yahan 'y' (labels) available hain aur humein naye data ke liye classification/prediction chahiye.
from sklearn.linear_model import LogisticRegression

X_sup = [[1], [2], [3], [4]]  # Input features
y_sup = [0, 0, 1, 1]          # Known labels (0 ya 1) — isliye supervised

sup_model = LogisticRegression()  # Simple linear classifier use kiya kyunki binary output chahiye
sup_model.fit(X_sup, y_sup)       # Model ko input + labels ke saath train kiya
pred_sup = sup_model.predict([[2.5]])  # Naye input par label predict kiya


# --- 2. UNSUPERVISED LEARNING ---unsupervised_supervised_reinforcement.py ml_code.py
# Kyun: Yahan koi labels nahi hain; sirf inputs ke basis par similar points ka group banana hai.
from sklearn.cluster import KMeans

X_unsup = [[1, 2], [1.5, 1.8], [8, 8], [8.5, 9]]  # Sirf features, koi 'y' nahi

unsup_model = KMeans(n_clusters=2, random_state=42)  # KMeans use kiya kyunki humein 2 clear clusters chahiye; random_state se result consistent rahega
clusters = unsup_model.fit_predict(X_unsup)        # Har point ko ek cluster ID assign kiya


# --- 3. REINFORCEMENT LEARNING ---
# Kyun: Static dataset nahi hai; agent try-and-error se reward badhane wali policy seekhta hai.
import gymnasium as gym  # Standard RL environment library use ki taaki state-action-reward loop mil sake

env = gym.make("CartPole-v1")  # Classic control environment jahan pole ko balance rakhna hai
state, info = env.reset()      # Episode start karke initial observation (state) liya

for _ in range(5):
    action = env.action_space.sample()  # Placeholder random action liya (real RL mein yahan policy/agent action choose karta hai)
    next_state, reward, terminated, truncated, info = env.step(action)  # Action execute karke reward aur next state liya
    state = next_state
    if terminated or truncated:
        state, info = env.reset()  # Episode khatam hone par environment reset kiya

env.close()  # Environment resources release kiye