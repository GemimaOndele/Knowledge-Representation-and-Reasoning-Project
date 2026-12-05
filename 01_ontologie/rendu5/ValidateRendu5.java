import java.io.File;
import org.semanticweb.owlapi.apibinding.OWLManager;
import org.semanticweb.owlapi.model.*;
import org.semanticweb.owlapi.reasoner.*;
import org.semanticweb.HermiT.ReasonerFactory;
public class ValidateRendu5 {
  static final String NS="http://www.example.org/menus-contraintes#";
  static void check(String label, boolean ok) {
    System.out.println(label+"="+ok);
    if(!ok) throw new AssertionError(label);
  }
  public static void main(String[] args) throws Exception {
    OWLOntologyManager m=OWLManager.createOWLOntologyManager();
    OWLOntology o=m.loadOntologyFromOntologyDocument(new File(args[0]));
    OWLDataFactory f=m.getOWLDataFactory();
    System.out.println("CLASSES="+o.getClassesInSignature().size()+" ROLES="+o.getObjectPropertiesInSignature().size()+" INDIVIDUALS="+o.getIndividualsInSignature().size()+" EQUIVALENCES="+o.getAxiomCount(AxiomType.EQUIVALENT_CLASSES));
    check("COUNTS",o.getClassesInSignature().size()==12 && o.getObjectPropertiesInSignature().size()==5 && o.getIndividualsInSignature().size()==10 && o.getAxiomCount(AxiomType.EQUIVALENT_CLASSES)==3);
    OWLReasoner r=new ReasonerFactory().createReasoner(o);
    try {
      System.out.println("REASONER="+r.getReasonerName()+" "+r.getReasonerVersion());
      check("CONSISTENT",r.isConsistent());
      r.precomputeInferences(InferenceType.CLASS_HIERARCHY, InferenceType.CLASS_ASSERTIONS);
      check("NO_UNSATISFIABLE_NAMED_CLASSES",r.getUnsatisfiableClasses().getEntitiesMinusBottom().isEmpty());
      OWLClass meat=f.getOWLClass(IRI.create(NS+"PlatContenantViande"));
      OWLClass animal=f.getOWLClass(IRI.create(NS+"PlatContenantProduitAnimal"));
      OWLAxiom ax=f.getOWLSubClassOfAxiom(meat,animal);
      check("INCLUSION_NOT_ASSERTED",!o.containsAxiom(ax));
      check("INFERRED_INCLUSION",r.isEntailed(ax));
      OWLNamedIndividual poulet=f.getOWLNamedIndividual(IRI.create(NS+"PouletRoti"));
      OWLNamedIndividual gratin=f.getOWLNamedIndividual(IRI.create(NS+"Gratin"));
      OWLNamedIndividual alice=f.getOWLNamedIndividual(IRI.create(NS+"Alice"));
      check("POULET_ROTI_INFERRED_TYPE",r.isEntailed(f.getOWLClassAssertionAxiom(meat,poulet)));
      check("GRATIN_INFERRED_TYPE",r.isEntailed(f.getOWLClassAssertionAxiom(animal,gratin)));
      OWLObjectProperty incompatible=f.getOWLObjectProperty(IRI.create(NS+"estIncompatibleAvec"));
      check("GRATIN_INCOMPATIBLE_ALICE",r.isEntailed(f.getOWLObjectPropertyAssertionAxiom(incompatible,gratin,alice)));
    } finally {r.dispose();}
  }
}
