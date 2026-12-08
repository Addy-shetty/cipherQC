// DET-JAVA-009: ML-KEM (PQC - no finding expected)
import javax.crypto.KEM;

public class MlKemSafe {
    public void generateKey() throws Exception {
        // JDK 24+ ML-KEM support
        KEM kem = KEM.getInstance("ML-KEM-768");
        // This is quantum-safe, should NOT produce a finding
    }
}
