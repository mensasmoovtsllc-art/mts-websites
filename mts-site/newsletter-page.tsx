import issuesData from "@/data/linkedinIssues.json";
import { PageHero } from "@/components/PageHero";

const SUBSCRIBE_URL =
    "https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7191447795717877761";
const NEWSLETTER_URL =
    "https://www.linkedin.com/newsletters/it-matters-the-edge-7191447795717877761/";

type Issue = { title: string; summary: string; date: string; url: string; image?: string; archive?: boolean };

export const metadata = {
    title: "Newsletter: IT Matters: The Edge",
    description:
        "IT Matters: The Edge, a LinkedIn newsletter of practical cybersecurity from a DoD cybersecurity engineer and doctoral researcher.",
    alternates: { canonical: "/newsletter" },
    openGraph: { title: "IT Matters: The Edge | MensaSmoov Technologies and Solutions", description: "A LinkedIn newsletter of practical cybersecurity from a DoD cybersecurity engineer and doctoral researcher.", url: "/newsletter", type: "website", siteName: "MensaSmoov Technologies and Solutions", images: [{ url: "/og-image.png", width: 1200, height: 630 }] },
};

function formatDate(value: string) {
    const [y, m, d] = value.split("-").map(Number);
    if (!y || !m || !d) return value;
    return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString("en-US", {
        year: "numeric",
        month: "long",
        day: "numeric",
        timeZone: "UTC",
    });
}

export default function NewsletterPage() {
    const all = [...((issuesData as { issues: Issue[] }).issues ?? [])].sort((a, b) =>
        b.date.localeCompare(a.date)
    );
    const latest = all.filter((i) => !i.archive);
    const archive = all.filter((i) => i.archive);

    const renderCards = (list: Issue[]) => (
        <div className="grid grid-cols-1 md:grid-cols-2 gap-8">
            {list.map((issue) => (
                <a
                    key={issue.url}
                    href={issue.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="block bg-white rounded-3xl border border-gray-100 shadow-sm hover:shadow-md transition-shadow overflow-hidden"
                >
                    {issue.image ? (
                        // eslint-disable-next-line @next/next/no-img-element
                        <img src={issue.image} alt={issue.title} loading="lazy" className="w-full aspect-[16/9] object-cover bg-gray-100" />
                    ) : null}
                    <div className="p-8">
                        <p className="text-sm text-[#05DDFB] font-medium mb-3">{formatDate(issue.date)}</p>
                        <h2 className="text-2xl text-[#00345C] font-normal leading-snug mb-3">{issue.title}</h2>
                        <p className="text-[#00345C]/70 font-light leading-relaxed mb-5">{issue.summary}</p>
                        <span className="text-[#0A66C2] font-medium">Read on LinkedIn</span>
                    </div>
                </a>
            ))}
        </div>
    );

    return (
        <div className="bg-gray-50 min-h-screen">
            {/* Hero Header */}
            <PageHero
                content={{
                    eyebrow: "Newsletter · IT Matters: The Edge",
                    titleLead: "Insights &",
                    titleAccent: "innovations.",
                    description:
                        "Practical cybersecurity from a DoD cybersecurity engineer and doctoral researcher. Every other Monday: lessons from RMF/ATO and continuous monitoring, what current research says about wireless and AI security, and hands-on how-tos from the lab. Sources cited, no hype.",
                    primaryCta: { label: "Subscribe on LinkedIn", href: "https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7191447795717877761" },
                    secondaryCta: { label: "Browse the archive", href: "#archive" },
                    facts: [
                        { label: "New series", value: "Starts January 4, 2027", live: true },
                        { label: "Schedule", value: "Every other Monday" },
                        { label: "Archive", value: `${all.length} issues` },
                    ],
                    cardTitle: "What you'll get",
                    cardItems: [
                        { title: "RMF and ATO, in practice", text: "Lessons from authorizing and monitoring DoD systems." },
                        { title: "Research, explained", text: "What current studies say about wireless and AI security." },
                        { title: "From the lab", text: "Hands-on how-tos you can try yourself." },
                    ],
                }}
            />
            <div className="container mx-auto px-6 py-16">
                <div className="grid grid-cols-1 lg:grid-cols-12 gap-12">
                    {/* Newsletter issues */}
                    <div className="lg:col-span-8 space-y-12">
                        <section>
                            <h2 className="text-3xl text-[#00345C] font-light mb-6">Latest issues</h2>
                            {latest.length === 0 ? (
                                <div className="bg-white p-12 rounded-3xl border border-gray-100 text-center shadow-sm">
                                    <p className="text-xl text-[#00345C]/70 font-light leading-relaxed mb-6">
                                        IT Matters: The Edge relaunches as a cybersecurity series on January 4, 2027.
                                    </p>
                                    <a
                                        href={SUBSCRIBE_URL}
                                        target="_blank"
                                        rel="noopener noreferrer"
                                        className="inline-block px-6 py-3 rounded-full bg-[#0A66C2] text-white font-medium"
                                    >
                                        Subscribe on LinkedIn
                                    </a>
                                </div>
                            ) : (
                                renderCards(latest)
                            )}
                        </section>
                        {archive.length > 0 ? (
                            <section id="archive" className="scroll-mt-20">
                                <h2 className="text-3xl text-[#00345C] font-light mb-2">Archive (2024–2026)</h2>
                                <p className="text-[#00345C]/70 font-light mb-6">
                                    Earlier articles on cybersecurity, AI and innovation strategy.
                                </p>
                                {renderCards(archive)}
                            </section>
                        ) : null}
                    </div>
                    {/* Sidebar: subscribe on LinkedIn */}
                    <div className="lg:col-span-4 space-y-12">
                        <div className="bg-[#00345C] text-white p-8 rounded-3xl shadow-sm">
                            <h3 className="text-2xl font-light mb-4">Stay ahead of the curve</h3>
                            <p className="text-white/70 font-light leading-relaxed mb-6">
                                Get each new issue of IT Matters: The Edge in your LinkedIn feed and inbox.
                            </p>
                            <a
                                href={SUBSCRIBE_URL}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="block text-center px-6 py-3 rounded-full bg-[#0A66C2] text-white font-medium"
                            >
                                Subscribe on LinkedIn
                            </a>
                            <a
                                href={NEWSLETTER_URL}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="block text-center mt-4 text-[#05DDFB] text-sm"
                            >
                                View all issues on LinkedIn
                            </a>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    );
}
