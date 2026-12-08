// DET-JAVA-004: RSA signature
import java.security.Signature;
import java.security.PrivateKey;

public class RsaSignature {
    public byte[] sign(byte[] data, PrivateKey privateKey) throws Exception {
        Signature sig = Signature.getInstance("SHA256withRSA");
        sig.initSign(privateKey);
        sig.update(data);
        return sig.sign();
    }
}
