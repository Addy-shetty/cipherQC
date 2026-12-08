import { Hero } from '@/components/Hero';
import { Problem } from '@/components/Problem';
import { HowItWorks } from '@/components/HowItWorks';
import { WhoItsFor } from '@/components/WhoItsFor';
import { Integrations } from '@/components/Integrations';
import { Compliance } from '@/components/Compliance';
import { Pricing } from '@/components/Pricing';
import { FAQ } from '@/components/FAQ';
import { Footer } from '@/components/Footer';

export default function LandingPage() {
  return (
    <main className="min-h-screen">
      <Hero />
      <Problem />
      <HowItWorks />
      <WhoItsFor />
      <Integrations />
      <Compliance />
      <Pricing />
      <FAQ />
      <Footer />
    </main>
  );
}
