import type { Metadata } from 'next';
import { Inter, JetBrains_Mono, Space_Grotesk } from 'next/font/google';
import '../styles/globals.css';

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-sans',
  display: 'swap',
});

const spaceGrotesk = Space_Grotesk({
  subsets: ['latin'],
  variable: '--font-display',
  display: 'swap',
});

const jetbrainsMono = JetBrains_Mono({
  subsets: ['latin'],
  variable: '--font-mono',
  display: 'swap',
});

export const metadata: Metadata = {
  title: 'CipherQC — Find Quantum-Vulnerable Crypto, Ship Tested Fixes',
  description:
    'CipherQC scans code, config, and certificates for RSA, ECC, and other quantum-vulnerable cryptography. Get risk-ranked findings and automated PRs that migrate to ML-KEM and ML-DSA.',
  keywords: [
    'post-quantum cryptography',
    'PQC migration',
    'ML-KEM',
    'ML-DSA',
    'NIST quantum',
    'CNSA 2.0',
    'crypto inventory',
    'CBOM',
  ],
  openGraph: {
    title: 'CipherQC — Find Quantum-Vulnerable Crypto, Ship Tested Fixes',
    description:
      'Scan your code for RSA and ECC. Get automated PRs that migrate to post-quantum algorithms.',
    type: 'website',
    locale: 'en_US',
  },
  robots: {
    index: true,
    follow: true,
  },
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} ${spaceGrotesk.variable} ${jetbrainsMono.variable}`}>
      <body>{children}</body>
    </html>
  );
}
