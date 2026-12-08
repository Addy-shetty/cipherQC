// DET-JAVA-006: ECDH key agreement
import javax.crypto.KeyAgreement;
import java.security.PrivateKey;
import java.security.PublicKey;

public class EcdhAgreement {
    public byte[] deriveSecret(PrivateKey privateKey, PublicKey peerPublicKey) throws Exception {
        KeyAgreement keyAgreement = KeyAgreement.getInstance("ECDH");
        keyAgreement.init(privateKey);
        keyAgreement.doPhase(peerPublicKey, true);
        return keyAgreement.generateSecret();
    }
}
