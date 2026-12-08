// DET-JAVA-011: RSA in comment (no finding expected)
public class RsaInComment {
    // This is just documentation:
    // Cipher.getInstance("RSA") would create an RSA cipher
    // But since it's in a comment, it should not be detected

    public void safeMethod() {
        System.out.println("No crypto here");
    }
}
