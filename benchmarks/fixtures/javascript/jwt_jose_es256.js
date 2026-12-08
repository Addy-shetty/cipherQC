// DET-JS-007: JWT ES256 with jose library
import * as jose from 'jose';

async function signJWT(payload, privateKey) {
    const jwt = await new jose.SignJWT(payload)
        .setProtectedHeader({ alg: 'ES256' })
        .sign(privateKey);
    return jwt;
}

export { signJWT };
