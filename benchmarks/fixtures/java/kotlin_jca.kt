// DET-JAVA-013: Kotlin calling JCA (should detect RSA)
package com.example.crypto

import javax.crypto.Cipher

class KotlinCrypto {
    fun encrypt(data: ByteArray, publicKey: java.security.PublicKey): ByteArray {
        val cipher = Cipher.getInstance("RSA")
        cipher.init(Cipher.ENCRYPT_MODE, publicKey)
        return cipher.doFinal(data)
    }
}
