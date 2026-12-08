// DET-JAVA-002: RSA key generation
import java.security.KeyPairGenerator;
import java.security.KeyPair;

public class RsaKeyGen {
    public KeyPair generateKeyPair() throws Exception {
        KeyPairGenerator keyGen = KeyPairGenerator.getInstance("RSA");
        keyGen.initialize(2048);
        return keyGen.generateKeyPair();
    }
}
