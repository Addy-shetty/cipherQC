// DET-JAVA-010: HMAC-SHA1 (safe - no finding expected)
import javax.crypto.Mac;
import javax.crypto.spec.SecretKeySpec;

public class HmacSha1Safe {
    public byte[] hmac(byte[] data, byte[] key) throws Exception {
        Mac mac = Mac.getInstance("HmacSHA1");
        SecretKeySpec secretKey = new SecretKeySpec(key, "HmacSHA1");
        mac.init(secretKey);
        return mac.doFinal(data);
    }
}
