"""Milestone-compatible command-line entry point; later stages import earlier modules unchanged."""
import argparse, json, os, tempfile
from pathlib import Path

def main():
    p=argparse.ArgumentParser(description='LegalEase milestone verification'); p.add_argument('stage',choices=['config','extract','index','ask','analyze']); p.add_argument('--file',default='samples/Apache-2.0.txt'); p.add_argument('--question',default='What are the conditions for redistribution?'); a=p.parse_args()
    if a.stage=='config':
        from .config import Settings
        s=Settings.from_env(); print(json.dumps({'cloud_project_configured':bool(s.project),'model_configured':bool(s.model),'location':s.location})); return
    from .ingest import extract
    from .chunk import segment
    f=Path(a.file); d=extract(f.name,f.read_bytes()); clauses=segment(d)
    if a.stage=='extract':
        from dataclasses import asdict
        print(json.dumps({'file':d.name,'warnings':d.warnings,'clauses':[asdict(c) for c in clauses]},ensure_ascii=False,indent=2)); return
    from .store import VectorStore
    with tempfile.TemporaryDirectory() as tmp:
        store=VectorStore(tmp)
        try:
            store.index(clauses)
            if a.stage=='index':
                from dataclasses import asdict
                result=[asdict(c) for c in store.retrieve(a.question)]
            else:
                from .ai import VertexEngine
                engine=VertexEngine(); result=engine.answer(a.question,store) if a.stage=='ask' else engine.analyze(clauses)
            print(json.dumps(result,ensure_ascii=False,indent=2))
        finally: store.close()
if __name__=='__main__': main()
