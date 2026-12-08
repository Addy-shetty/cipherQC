// DET-JAVA-003: ECC key generation
import java.security.KeyPairGenerator;
import java.security.KeyPair;

public class EcKeyGen {
    public KeyPair generateKeyPair() throws Exception {
        KeyPairGenerator keyGen = KeyPairGenerator.getInstance("EC");
        keyGen.initialize(256);
        return keyGen.generateKeyPair();
    }
}
