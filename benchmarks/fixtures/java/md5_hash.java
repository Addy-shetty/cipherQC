// DET-JAVA-007: MD5 hash (classically weak)
import java.security.MessageDigest;

public class Md5Hash {
    public byte[] hash(byte[] data) throws Exception {
        MessageDigest md = MessageDigest.getInstance("MD5");
        return md.digest(data);
    }
}
