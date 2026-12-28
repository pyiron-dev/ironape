import unittest

from rdflib import Graph

from ironape.converter import knowledge_graph_to_ape


class TestKnowledgeGraphToApe(unittest.TestCase):
    def test_knowledge_graph_to_ape_empty_graph(self):
        graph = Graph()
        all_data, g_onto = knowledge_graph_to_ape(graph)
        assert all_data == []
        assert g_onto is not None

    def test_populated_graph_with_optional_uri(self):
        graph = Graph().parse(
            data="""
                @prefix ex: <http://example.org/> .
                @prefix pmd: <https://w3id.org/pmd/co/PMD_> .
                @prefix iao: <http://purl.obolibrary.org/obo/IAO_> .
                @prefix bfo: <http://purl.obolibrary.org/obo/BFO_> .
                @prefix owl: <http://www.w3.org/2002/07/owl#> .

                ex:software a pmd:0000010 ;
                    iao:0000235 [ a pmd:0000100 ; pmd:0000006 "ToolName" ],
                                [ a iao:0020000 ; pmd:0000006 "tool-id" ] ;
                    bfo:0000051 [
                        a pmd:0000014, [ a owl:Restriction ;
                            owl:allValuesFrom ex:InputType ;
                            owl:onProperty iao:0000136 ] ;
                        pmd:0001857 0
                    ], [
                        a [ a owl:Restriction ;
                            owl:allValuesFrom ex:OutputType ;
                            owl:onProperty iao:0000136 ] ;
                        pmd:0001857 0
                    ] .
            """,
            format="turtle",
        )
        data, _ = knowledge_graph_to_ape(graph)
        assert len(data) == 1
        assert data[0]["label"] == "ToolName"
        assert data[0]["id"] == "tool-id"
        assert data[0]["inputs"] == [{"Type": ["InputType"]}]
        assert data[0]["outputs"] == [{"Type": ["OutputType"]}]

        graph.parse(
            data="""
                @prefix ex: <http://example.org/> .
                @prefix iao: <http://purl.obolibrary.org/obo/IAO_> .
                ex:software iao:0000136 [ a ex:ExplicitTool ] .
            """,
            format="turtle",
        )
        data, _ = knowledge_graph_to_ape(graph)
        assert data[0]["taxonomyOperations"] == ["ExplicitTool"]


if __name__ == "__main__":
    unittest.main()
