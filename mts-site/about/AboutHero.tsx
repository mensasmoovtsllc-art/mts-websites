import { Button } from "@/components/Button";

export interface AboutHeroContent {
  eyebrow?: string;
  titleLead?: string;
  titleAccent?: string;
  description?: string;
  quote?: string;
  quoteBy?: string;
  photo?: string;
  photoName?: string;
  photoRole?: string;
  primaryCta?: { label: string; href: string };
  secondaryCta?: { label: string; href: string };
  facts?: { label: string; value: string }[];
}

export function AboutHero({ content, photoSrc }: { content: AboutHeroContent; photoSrc?: string }) {
  const {
    eyebrow = "About MensaSmoov",
    titleLead = "Built by a veteran.",
    titleAccent = "Rooted in Ghana.",
    description,
    quote,
    quoteBy,
    photoName,
    photoRole,
    primaryCta,
    secondaryCta,
    facts = [],
  } = content;

  return (
    <section className="relative overflow-hidden bg-[#00203A] text-white">
      <style>{`
        @keyframes ah-fade { from { opacity: 0; transform: translateY(18px) } to { opacity: 1; transform: none } }
        @keyframes ah-ripple { 0% { transform: scale(.6); opacity: .5 } 100% { transform: scale(1.6); opacity: 0 } }
        @keyframes ah-sun { 0%,100% { opacity: .5 } 50% { opacity: .8 } }
        .ah-in { animation: ah-fade .9s ease-out both }
        .ah-ripple { animation: ah-ripple 6s ease-out infinite }
        .ah-sun { animation: ah-sun 7s ease-in-out infinite }
        @media (prefers-reduced-motion: reduce) { .ah-in, .ah-ripple, .ah-sun { animation: none !important; opacity: 1 } .ah-ripple { display: none } }
      `}</style>

      <div className="absolute inset-0" aria-hidden="true">
        <div className="absolute inset-0 bg-[radial-gradient(ellipse_at_top_left,rgba(5,221,251,0.18),transparent_55%)]" />
        <div className="ah-sun absolute -bottom-48 -right-32 w-[36rem] h-[36rem] rounded-full bg-[radial-gradient(circle,rgba(241,196,15,0.35)_0%,rgba(241,196,15,0.08)_45%,transparent_70%)]" />
        <div className="absolute inset-0 opacity-[0.07] bg-[radial-gradient(circle,#ffffff_1px,transparent_1px)] [background-size:28px_28px]" />
      </div>

      <div className="relative z-10 container mx-auto px-6 py-24 lg:py-28 grid grid-cols-1 lg:grid-cols-12 gap-14 items-center">
        <div className="lg:col-span-7 ah-in">
          <div className="inline-flex items-center gap-3 mb-8 px-4 py-2 rounded-full border border-[#05DDFB]/40 bg-[#05DDFB]/10 text-[#05DDFB] text-sm tracking-[0.2em] uppercase">
            <span className="w-2 h-2 rounded-full bg-[#F1C40F]" />
            {eyebrow}
          </div>
          <h1 className="mb-8 leading-[1.05] text-5xl md:text-6xl xl:text-[4.25rem] font-semibold tracking-tight">
            <span className="block text-white">{titleLead}</span>
            <span className="block pb-[0.12em] bg-linear-to-r from-[#05DDFB] via-[#7CEBFF] to-[#F1C40F] bg-clip-text text-transparent">
              {titleAccent}
            </span>
          </h1>
          {description && <p className="mb-10 max-w-xl text-white/85 text-xl leading-relaxed">{description}</p>}

          {quote && (
            <figure className="mb-10 max-w-xl border-l-4 border-[#F1C40F] pl-6">
              <blockquote className="text-white/90 text-lg italic leading-relaxed">“{quote}”</blockquote>
              {quoteBy && <figcaption className="mt-3 text-white/60 text-sm tracking-wide">— {quoteBy}</figcaption>}
            </figure>
          )}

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

          {facts.length > 0 && (
            <dl className="flex flex-wrap gap-x-10 gap-y-4 pt-8 border-t border-white/15">
              {facts.map((f) => (
                <div key={f.label}>
                  <dt className="text-white/55 text-xs tracking-[0.18em] uppercase mb-1">{f.label}</dt>
                  <dd className="text-lg text-white">{f.value}</dd>
                </div>
              ))}
            </dl>
          )}
        </div>

        <div className="lg:col-span-5 ah-in" style={{ animationDelay: ".2s" }}>
          <div className="relative mx-auto max-w-sm">
            <span className="ah-ripple absolute inset-0 rounded-[2rem] border-2 border-[#05DDFB]/40" aria-hidden="true" />
            <span className="ah-ripple absolute inset-0 rounded-[2rem] border-2 border-[#05DDFB]/30" style={{ animationDelay: "3s" }} aria-hidden="true" />
            <div className="relative rounded-[2rem] overflow-hidden border border-white/15 shadow-[0_30px_80px_rgba(0,0,0,0.45)] bg-[#00345C]">
              {photoSrc && <img src={photoSrc} alt={photoName ?? "Founder"} className="w-full aspect-[4/5] object-cover" />}
              <div className="absolute inset-x-0 bottom-0 p-6 bg-linear-to-t from-[#00203A] via-[#00203A]/80 to-transparent">
                {photoName && <div className="text-xl font-semibold">{photoName}</div>}
                {photoRole && <div className="text-[#05DDFB] text-sm tracking-wide">{photoRole}</div>}
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
