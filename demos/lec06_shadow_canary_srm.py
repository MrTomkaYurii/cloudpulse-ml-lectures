"""Lecture 06 Live Demo: SHA-256 Sticky Bucket & Sample Ratio Mismatch (SRM)."""
import hashlib
from scipy.stats import chi2

def sticky_bucket(client_id: str, salt: str = "bikepulse_v06") -> float:
    h = hashlib.sha256(f"{salt}:{client_id}".encode()).hexdigest()
    return int(h[:16], 16) / float(16**16)

def main() -> None:
    buckets = [sticky_bucket(f"rider_{i}") for i in range(1000)]
    n_chall = sum(b < 0.20 for b in buckets)
    n_champ = 1000 - n_chall
    chi2_stat = ((n_champ - 800) ** 2) / 800 + ((n_chall - 200) ** 2) / 200
    p_val = float(chi2.sf(chi2_stat, df=1))
    print(f"Sticky Canary 20%: champ={n_champ}, chall={n_chall}, chi2={chi2_stat:.3f}, p={p_val:.4f}, SRM={p_val < 0.01}")

if __name__ == "__main__":
    main()
