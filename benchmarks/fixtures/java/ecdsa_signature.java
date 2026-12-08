// DET-JAVA-005: ECDSA signature
import java.security.Signature;
import java.security.PrivateKey;

public class EcdsaSignature {
    public byte[] sign(byte[] data, PrivateKey privateKey) throws Exception {
        Signature sig = Signature.getInstance("SHA256withECDSA");
        sig.initSign(privateKey);
        sig.update(data);
        return sig.sign();
    }
}
