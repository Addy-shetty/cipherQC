const deadlines = [
  {
    standard: 'NIST IR 8547',
    deadline: 'Deprecated 2030, disallowed 2035',
    link: 'https://csrc.nist.gov/pubs/ir/8547/ipd',
  },
  {
    standard: 'CNSA 2.0',
    deadline: 'NSS acquisition gate: 1 Jan 2027',
    link: 'https://media.defense.gov/2022/Sep/07/2003071834/-1/-1/0/CSA_CNSA_2.0_ALGORITHMS_.PDF',
  },
  {
    standard: 'India DST',
    deadline: 'Enterprises: foundations 2028, high-priority 2030',
    link: 'https://dst.gov.in/national-quantum-mission',
  },
  {
    standard: 'EU',
    deadline: 'High-risk by 2030, complete by 2035',
    link: 'https://www.enisa.europa.eu/publications/post-quantum-cryptography-current-state-and-quantum-mitigation',
  },
];

export function Problem() {
  return (
    <section className="bg-bg-secondary py-16 px-4" id="problem">
      <div className="max-w-4xl mx-auto">
        <h2 className="text-2xl md:text-3xl font-bold text-foreground mb-4 text-center">
          Quantum computers will break today&apos;s encryption.
          <br />
          The deadlines are real.
        </h2>

        <div className="overflow-x-auto mt-8">
          <table className="w-full text-left">
            <thead>
              <tr className="border-b">
                <th className="py-3 px-4 font-semibold text-foreground">
                  Standard
                </th>
                <th className="py-3 px-4 font-semibold text-foreground">
                  Deadline
                </th>
              </tr>
            </thead>
            <tbody>
              {deadlines.map((item) => (
                <tr key={item.standard} className="border-b">
                  <td className="py-3 px-4">
                    <a
                      href={item.link}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="text-accent hover:underline"
                    >
                      {item.standard}
                    </a>
                  </td>
                  <td className="py-3 px-4 text-text-secondary">
                    {item.deadline}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        <p className="mt-8 text-text-secondary text-center max-w-2xl mx-auto">
          Most organisations don&apos;t know where their quantum-vulnerable
          crypto lives. Finding it manually is slow. Migrating it safely
          requires expertise most teams lack. Proving compliance requires
          evidence auditors accept.
        </p>
      </div>
    </section>
  );
}
