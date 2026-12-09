import { Nav } from '@/components/Nav';
import { Hero } from '@/components/Hero';
import { Timeline } from '@/components/Timeline';
import { HowItWorks } from '@/components/HowItWorks';
import { WhoItsFor } from '@/components/WhoItsFor';
import { Integrations } from '@/components/Integrations';
import { Compliance } from '@/components/Compliance';
import { Pricing } from '@/components/Pricing';
import { FAQ } from '@/components/FAQ';
import { Footer } from '@/components/Footer';

export default function LandingPage() {
  return (
    <>
      <Nav />
      <main>
        <Hero />
        <Timeline />
        <HowItWorks />
        <WhoItsFor />
        <Integrations />
        <Compliance />
        <Pricing />
        <FAQ />
      </main>
      <Footer />
    </>
  );
}
