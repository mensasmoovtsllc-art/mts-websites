import { Button } from "@/components/Button";

export interface InnovationHeroContent {
  eyebrow?: string;
  titleLead?: string;
  titleAccent?: string;
  description?: string;
  primaryCta?: { label: string; href: string };
  secondaryCta?: { label: string; href: string };
  status?: { label: string; value: string; live?: boolean }[];
  flow?: string[];
}

const DROPS = [
  { left: "8%", delay: "0s", dur: "7s", size: 10 },
  { left: "18%", delay: "2.5s", dur: "9s", size: 6 },
  { left: "31%", delay: "1.2s", dur: "8s", size: 8 },
  { left: "47%", delay: "4s", dur: "10s", size: 5 },
  { left: "62%", delay: "0.6s", dur: "7.5s", size: 9 },
  { left: "74%", delay: "3.2s", dur: "8.5s", size: 6 },
  { left: "86%", delay: "1.8s", dur: "9.5s", size: 8 },
  { left: "94%", delay: "5s", dur: "8s", size: 5 },
];

export function InnovationHero({
  content,
  backgroundVideo,
}: {
  content: InnovationHeroContent;
  backgroundVideo?: string;
}) {
  const {
    eyebrow = "Water from air · Power from sun",
    titleLead = "Drinking water,",
    titleAccent = "pulled from the air.",
    description,
    primaryCta,
    secondaryCta,
    status = [],
    flow = [],
  } = content;

  return (
    <section className="relative min-h-[88vh] flex items-center overflow-hidden bg-[#00203A] text-white">
      <style>{`
        @keyframes ih-rise { 0% { transform: translateY(0) scale(.6); opacity: 0 } 15% { opacity: .9 } 85% { opacity: .5 } 100% { transform: translateY(-85vh) scale(1); opacity: 0 } }
        @keyframes ih-sun { 0%,100% { opacity: .55; transform: scale(1) } 50% { opacity: .8; transform: scale(1.08) } }
        @keyframes ih-pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(52,211,153,.7) } 70% { box-shadow: 0 0 0 10px rgba(52,211,153,0) } }
        @keyframes ih-drip { 0% { transform: translateY(-6px) scale(.4); opacity: 0 } 40% { opacity: 1 } 70% { transform: translateY(0) scale(1); opacity: 1 } 100% { transform: translateY(46px) scale(.9); opacity: 0 } }
        @keyframes ih-fade { from { opacity: 0; transform: translateY(18px) } to { opacity: 1; transform: none } }
        .ih-drop { animation: ih-rise linear infinite }
        .ih-sun { animation: ih-sun 6s ease-in-out infinite }
        .ih-live { animation: ih-pulse 2s infinite }
        .ih-drip { animation: ih-drip 2.6s ease-in infinite }
        .ih-in { animation: ih-fade .9s ease-out both }
        @media (prefers-reduced-motion: reduce) { .ih-drop, .ih-sun, .ih-live, .ih-drip, .ih-in { animation: none !important; opacity: 1 } .ih-drop { display: none } }
      `}</style>

      {/* Background: video, deep-blue wash, sun glow, rising droplets */}
      <div className="absolute inset-0 z-0" aria-hidden="true">
        {backgroundVideo && (
          <video autoPlay loop muted playsInline className="w-full h-full object-cover opacity-40">
            <source src={backgroundVideo} type="video/mp4" />
          </video>
        )}
        <div className="absolute inset-0 bg-linear-to-r from-[#00203A] via-[#00345C]/85 to-[#00345C]/30" />
        <div className="ih-sun absolute -top-40 -right-40 w-[38rem] h-[38rem] rounded-full bg-[radial-gradient(circle,rgba(241,196,15,0.55)_0%,rgba(241,196,15,0.12)_40%,transparent_70%)]" />
        <div className="absolute inset-x-0 bottom-0 h-40 bg-linear-to-t from-[#00203A] to-transparent" />
        {DROPS.map((d, i) => (
          <span
            key={i}
            className="ih-drop absolute bottom-0 rounded-full bg-[#05DDFB]/70"
            style={{ left: d.left, width: d.size, height: d.size * 1.3, animationDelay: d.delay, animationDuration: d.dur, borderRadius: "50% 50% 50% 50% / 60% 60% 40% 40%" }}
          />
        ))}
      </div>

      <div className="relative z-10 container mx-auto px-6 py-24 grid grid-cols-1 lg:grid-cols-12 gap-12 items-center">
        {/* Copy */}
        <div className="lg:col-span-7 ih-in">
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
          {description && (
            <p className="mb-10 max-w-xl text-white/85 text-xl leading-relaxed">{description}</p>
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
          {status.length > 0 && (
            <dl className="flex flex-wrap gap-x-10 gap-y-4 pt-8 border-t border-white/15">
              {status.map((s) => (
                <div key={s.label}>
                  <dt className="text-white/55 text-xs tracking-[0.18em] uppercase mb-1">{s.label}</dt>
                  <dd className="flex items-center gap-2 text-lg text-white">
                    {s.live && <span className="ih-live w-2.5 h-2.5 rounded-full bg-emerald-400" />}
                    {s.value}
                  </dd>
                </div>
              ))}
            </dl>
          )}
        </div>

        {/* How it works, at a glance */}
        {flow.length > 0 && (
          <div className="lg:col-span-5 ih-in" style={{ animationDelay: ".25s" }}>
            <div className="relative rounded-2xl border border-white/15 bg-white/[0.06] backdrop-blur-md p-8 shadow-[0_30px_80px_rgba(0,0,0,0.35)]">
              <div className="text-[#05DDFB] text-xs tracking-[0.2em] uppercase mb-6">How it works</div>
              <ol className="space-y-5">
                {flow.map((step, i) => (
                  <li key={step} className="flex items-center gap-4">
                    <span className="shrink-0 w-11 h-11 rounded-full border border-[#05DDFB]/50 bg-[#05DDFB]/15 text-[#05DDFB] flex items-center justify-center font-medium">
                      {i + 1}
                    </span>
                    <span className="text-white/90 text-lg">{step}</span>
                  </li>
                ))}
              </ol>
              <div className="mt-8 flex items-end gap-6">
                <div className="relative w-24 h-16 rounded-md bg-linear-to-b from-[#7CEBFF]/40 to-[#05DDFB]/10 border border-[#05DDFB]/40 overflow-hidden">
                  <div className="absolute inset-x-2 top-2 space-y-1.5">
                    <div className="h-0.5 bg-[#05DDFB]/70" />
                    <div className="h-0.5 bg-[#05DDFB]/70" />
                    <div className="h-0.5 bg-[#05DDFB]/70" />
                  </div>
                </div>
                <div className="relative h-16 w-6">
                  <span className="ih-drip absolute left-1 top-0 w-4 h-5 bg-[#05DDFB]" style={{ borderRadius: "50% 50% 50% 50% / 60% 60% 40% 40%" }} />
                </div>
                <p className="text-white/60 text-sm leading-snug">Cold coil pulls moisture out of warm, humid air. Every drop is filtered and treated before anyone drinks it.</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </section>
  );
}
