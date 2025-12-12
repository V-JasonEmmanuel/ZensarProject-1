import ForceGraph2D from "react-force-graph-2d";

type Props = { graph: any };

export function GraphView({ graph }: Props) {
  if (!graph?.nodes?.length) return <p className="text-sm text-slate-500">Graph not available.</p>;
  return (
    <div className="h-96 rounded-lg border bg-white p-2 shadow-sm">
      <ForceGraph2D
        graphData={graph}
        width={800}
        height={360}
        nodeLabel={(node: any) => node.id}
        nodeAutoColorBy="group"
        linkDirectionalParticles={2}
        linkDirectionalParticleSpeed={0.005}
      />
    </div>
  );
}

