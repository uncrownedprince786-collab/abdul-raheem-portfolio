import Reveal from "@/components/Reveal";
import { capabilities } from "@/app/data";

export default function Capabilities() {
  return (
    <section id="services" className="border-t border-border bg-card">
      <div className="mx-auto max-w-[1140px] px-6 py-20 sm:py-24">
        <Reveal>
          <h2 className="text-2xl font-semibold tracking-tight text-text sm:text-3xl">
            What I do
          </h2>
          <p className="mt-3 max-w-[620px] text-text-secondary">
            Four things I own on a project — from the first client conversation
            to a product that is live, tested, and maintained.
          </p>
        </Reveal>

        <div className="mt-12 grid gap-6 sm:grid-cols-2">
          {capabilities.map((c, i) => (
            <Reveal key={c.title} delay={i * 60}>
              <div className="flex h-full flex-col rounded-xl border border-border bg-bg p-7">
                <span className="text-sm font-semibold text-accent-soft">
                  0{i + 1}
                </span>
                <h3 className="mt-3 text-lg font-semibold text-text">
                  {c.title}
                </h3>
                <p className="mt-2 text-[15px] text-text-secondary">{c.body}</p>
              </div>
            </Reveal>
          ))}
        </div>
      </div>
    </section>
  );
}
