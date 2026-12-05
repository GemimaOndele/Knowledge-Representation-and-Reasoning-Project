import java.io.*;
import java.util.*;
import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.reasoner.*;
import org.semanticweb.owlapi.formats.TurtleDocumentFormat;
import org.semanticweb.HermiT.ReasonerFactory;

public class ValidateOntology {
  static String n(OWLEntity x) { return x.getIRI().toString().replace("http://www.example.org/menus-contraintes#", ""); }
  public static void main(String[] args) throws Exception {
    var m=OWLManager.createOWLOntologyManager();
    var o=m.loadOntologyFromOntologyDocument(new File(args[0]));
    var f=m.getOWLDataFactory();
    System.out.println("FILE="+new File(args[0]).getCanonicalPath());
    System.out.println("REASONER=HermiT 1.4.3.456 (installed Protege plugin)");
    System.out.println("AXIOMS="+o.getAxiomCount()+" CLASSES="+o.getClassesInSignature().size()+" INDIVIDUALS="+o.getIndividualsInSignature().size());
    System.out.println("SWRL="+o.getAxiomCount(AxiomType.SWRL_RULE)+" EQUIVALENCES="+o.getAxiomCount(AxiomType.EQUIVALENT_CLASSES));
    var r=new ReasonerFactory().createReasoner(o);
    boolean consistent=r.isConsistent();
    System.out.println("CONSISTENT="+consistent);
    if(!consistent) { r.dispose(); System.exit(2); }
    r.precomputeInferences(InferenceType.CLASS_HIERARCHY,InferenceType.CLASS_ASSERTIONS,InferenceType.OBJECT_PROPERTY_ASSERTIONS);
    var unsat=r.getUnsatisfiableClasses().getEntitiesMinusBottom();
    System.out.println("UNSATISFIABLE_NAMED_CLASSES="+unsat.size());
    for(var c:unsat) System.out.println("UNSAT="+n(c));
    var inferred=new HashSet<OWLAxiom>();
    for(var c:new TreeSet<OWLClass>(o.getClassesInSignature())) {
      System.out.println("CLASS="+n(c)+" DIRECT_SUPERS="+r.getSuperClasses(c,true));
      System.out.println("EQUIVALENT="+n(c)+" "+r.getEquivalentClasses(c));
      for(var s:r.getSuperClasses(c,false).getFlattened()) inferred.add(f.getOWLSubClassOfAxiom(c,s));
    }
    for(var i:new TreeSet<OWLNamedIndividual>(o.getIndividualsInSignature())) {
      for(var c:r.getTypes(i,false).getFlattened()) {
        var a=f.getOWLClassAssertionAxiom(c,i); inferred.add(a);
        if(!o.containsAxiom(a)) System.out.println("INFERRED_TYPE="+n(i)+" : "+n(c));
      }
      for(var p:o.getObjectPropertiesInSignature()) for(var j:r.getObjectPropertyValues(i,p).getFlattened()) {
        var a=f.getOWLObjectPropertyAssertionAxiom(p,i,j); inferred.add(a);
        if(!o.containsAxiom(a)) System.out.println("INFERRED_PROPERTY="+n(i)+" "+n(p)+" "+n(j));
      }
    }
    var out=m.createOntology(); m.addAxioms(out,o.getAxioms()); m.addAxioms(out,inferred);
    m.saveOntology(out,new TurtleDocumentFormat(),IRI.create(new File(args[1])));
    System.out.println("MATERIALIZED_AXIOMS="+out.getAxiomCount());
    r.dispose();
    if(!unsat.isEmpty()) System.exit(3);
  }
}
