// DET-JAVA-012: RSA in string literal (no finding expected)
public class RsaInString {
    public void logUsage() {
        // This is just a log message, not actual crypto usage
        System.out.println("using RSA encryption for key transport");
        log("Algorithm: RSA/ECB/PKCS1Padding");
    }

    private void log(String msg) {
        System.out.println(msg);
    }
}
