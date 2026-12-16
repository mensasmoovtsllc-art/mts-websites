import { Button } from "@/components/Button";

export interface PageHeroContent {
  eyebrow?: string;
  titleLead?: string;
  titleAccent?: string;
  description?: string;
  primaryCta?: { label: string; href: string };
  secondaryCta?: { label: string; href: string };
  facts?: { label: string; value: string; live?: boolean }[];
  cardTitle?: string;
  cardItems?: { title: string; text: string }[];
}

export function PageHero({ content, backgroundVideo }: { content: PageHeroContent; backgroundVideo?: string }) {
  const { eyebrow, titleLead, titleAccent, description, primaryCta, secondaryCta, facts = [], cardTitle, cardItems = [] } = content;

  return (
    <section className="relative min-h-[80vh] flex items-center overflow-hidden bg-[#00203A] text-white">
      <style>{`
        @keyframes ph-fade { from { opacity: 0; transform: translateY(18px) } to { opacity: 1; transform: none } }
        @keyframes ph-sun { 0%,100% { opacity: .5; transform: scale(1) } 50% { opacity: .8; transform: scale(1.06) } }
        @keyframes ph-pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(52,211,153,.7) } 70% { box-shadow: 0 0 0 10px rgba(52,211,153,0) } }
        .ph-in { animation: ph-fade .9s ease-out both }
        .ph-sun { animation: ph-sun 7s ease-in-out infinite }
        .ph-live { animation: ph-pulse 2s infinite }
        @media (prefers-reduced-motion: reduce) { .ph-in, .ph-sun, .ph-live { animation: none !important; opacity: 1 } }
      `}</style>

      <div className="absolute inset-0 z-0" aria-hidden="true">
        {backgroundVideo && (
          <video autoPlay loop muted playsInline className="w-full h-full object-cover opacity-35">
            <source src={backgroundVideo} type="video/mp4" />
          </video>
        )}
        <div className="absolute inset-0 bg-linear-to-r from-[#00203A] via-[#00345C]/85 to-[#00345C]/35" />
        <div className="ph-sun absolute -top-40 -right-40 w-[36rem] h-[36rem] rounded-full bg-[radial-gradient(circle,rgba(241,196,15,0.45)_0%,rgba(241,196,15,0.1)_40%,transparent_70%)]" />
        <div className="absolute inset-x-0 bottom-0 h-32 bg-linear-to-t from-[#00203A] to-transparent" />
      </div>

      <div className="relative z-10 container mx-auto px-6 py-24 grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
        <div className="lg:col-span-7 ph-in">
          {eyebrow && (
            <div className="inline-flex items-center gap-3 mb-8 px-4 py-2 rounded-full border border-[#05DDFB]/40 bg-[#05DDFB]/10 text-[#05DDFB] text-sm tracking-[0.2em] uppercase">
              <span className="w-2 h-2 rounded-full bg-[#F1C40F]" />
              {eyebrow}
            </div>
          )}
          <h1 className="mb-8 leading-[1.05] text-5xl md:text-6xl xl:text-[4.25rem] font-semibold tracking-tight">
            {titleLead && <span className="block text-white">{titleLead}</span>}
            {titleAccent && (
              <span className="block pb-[0.12em] bg-linear-to-r from-[#05DDFB] via-[#7CEBFF] to-[#F1C40F] bg-clip-text text-transparent">
                {titleAccent}
              </span>
            )}
          </h1>
          {description && <p className="mb-10 max-w-xl text-white/85 text-xl leading-relaxed">{description}</p>}
          {(primaryCta || secondaryCta) && (
            <div className="flex flex-wrap gap-4 mb-12">
              {primaryCta && (
                <Button variant="secondary" href={primaryCta.href} className="px-8 py-4 text-lg font-medium">
                  {primaryCta.label} →
                </Button>
              )}
              {secondaryCta && (
                <Button variant="primary" href={secondaryCta.href} className="px-8 py-4 text-lg font-medium">
                  {secondaryCta.label}
                </Button>
              )}
            </div>
          )}
          {facts.length > 0 && (
            <dl className="flex flex-wrap gap-x-10 gap-y-4 pt-8 border-t border-white/15">
              {facts.map((f) => (
                <div key={f.label}>
                  <dt className="text-white/55 text-xs tracking-[0.18em] uppercase mb-1">{f.label}</dt>
                  <dd className="flex items-center gap-2 text-lg text-white">
                    {f.live && <span className="ph-live w-2.5 h-2.5 rounded-full bg-emerald-400" />}
                    {f.value}
                  </dd>
                </div>
              ))}
            </dl>
          )}
        </div>

        {cardItems.length > 0 && (
          <div className="lg:col-span-5 ph-in" style={{ animationDelay: ".25s" }}>
            <div className="rounded-2xl border border-white/15 bg-white/[0.06] backdrop-blur-md p-8 shadow-[0_30px_80px_rgba(0,0,0,0.35)]">
              {cardTitle && <div className="text-[#05DDFB] text-xs tracking-[0.2em] uppercase mb-6">{cardTitle}</div>}
              <ul className="space-y-6">
                {cardItems.map((it) => (
                  <li key={it.title} className="flex gap-4">
                    <span className="mt-2 shrink-0 w-2.5 h-2.5 rounded-full bg-[#F1C40F]" />
                    <div>
                      <div className="text-white text-lg font-medium">{it.title}</div>
                      <div className="text-white/70">{it.text}</div>
                    </div>
                  </li>
                ))}
              </ul>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
