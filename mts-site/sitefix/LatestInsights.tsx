import issuesData from "@/data/linkedinIssues.json";
import Link from "next/link";
import { ArrowRight } from "lucide-react";

type Issue = { title: string; summary: string; date: string; url: string; image?: string };

const SUBSCRIBE_URL =
  "https://www.linkedin.com/build-relation/newsletter-follow?entityUrn=7191447795717877761";

function formatDate(value: string) {
  const [y, m, d] = value.split("-").map(Number);
  if (!y || !m || !d) return value;
  return new Date(Date.UTC(y, m - 1, d)).toLocaleDateString("en-US", {
    year: "numeric",
    month: "short",
    day: "numeric",
    timeZone: "UTC",
  });
}

export async function LatestInsights() {
  const issues = ((issuesData as { issues?: Issue[] }).issues ?? [])
    .slice()
    .sort((a, b) => (a.date < b.date ? 1 : -1))
    .slice(0, 3);

  return (
    <section className="py-24 bg-gray-50">
      <div className="container mx-auto px-6">
        <div className="flex flex-col md:flex-row justify-between items-end mb-12 gap-6">
          <div className="text-center md:text-left w-full md:w-auto">
            <div className="text-[#00345C] text-sm font-bold tracking-wider uppercase mb-4">
              IT Matters: The Edge
            </div>
            <h2 className="text-[#00345C] text-3xl md:text-5xl font-light">
              Latest from the <span className="text-[#05DDFB] font-normal">newsletter</span>
            </h2>
          </div>
          <div className="flex gap-4 w-full md:w-auto justify-center">
            <Link
              href="/newsletter"
              className="inline-flex items-center gap-2 text-[#00345C] font-semibold hover:text-[#05DDFB] transition-colors"
            >
              All issues
              <ArrowRight className="w-4 h-4" />
            </Link>
            <a
              href={SUBSCRIBE_URL}
              target="_blank"
              rel="noopener noreferrer"
              className="inline-flex items-center px-5 py-2 rounded-sm bg-[#05DDFB] text-[#00345C] font-semibold hover:shadow-[0_0_30px_rgba(5,221,251,0.4)] transition-all"
            >
              Subscribe on LinkedIn
            </a>
          </div>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8">
          {issues.map((issue) => (
            <a
              key={issue.url}
              href={issue.url}
              target="_blank"
              rel="noopener noreferrer"
              className="group bg-white border border-gray-100 hover:border-[#05DDFB] transition-all overflow-hidden flex flex-col"
            >
              {issue.image && (
                <img
                  src={issue.image}
                  alt={issue.title}
                  loading="lazy"
                  className="w-full aspect-[16/9] object-cover bg-gray-100"
                />
              )}
              <div className="p-6 flex flex-col flex-1">
                <div className="text-sm text-[#3A3A3A]/70 mb-2">{formatDate(issue.date)}</div>
                <h3 className="text-[#00345C] text-lg mb-3 group-hover:text-[#05DDFB] transition-colors">
                  {issue.title}
                </h3>
                <p className="text-[#3A3A3A] text-sm flex-1">{issue.summary}</p>
                <span className="mt-4 text-[#00345C] font-semibold text-sm">Read on LinkedIn →</span>
              </div>
            </a>
          ))}
        </div>
      </div>
    </section>
  );
}
