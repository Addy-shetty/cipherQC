// DET-JAVA-001: RSA key transport
import javax.crypto.Cipher;
import java.security.KeyPairGenerator;

public class RsaCipher {
    public byte[] encrypt(byte[] data, java.security.PublicKey publicKey) throws Exception {
        Cipher cipher = Cipher.getInstance("RSA/ECB/PKCS1Padding");
        cipher.init(Cipher.ENCRYPT_MODE, publicKey);
        return cipher.doFinal(data);
    }
}
