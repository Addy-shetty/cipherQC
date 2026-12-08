// DET-JAVA-008: SHA-1 hash
import java.security.MessageDigest;

public class Sha1Hash {
    public byte[] hash(byte[] data) throws Exception {
        MessageDigest md = MessageDigest.getInstance("SHA-1");
        return md.digest(data);
    }
}
